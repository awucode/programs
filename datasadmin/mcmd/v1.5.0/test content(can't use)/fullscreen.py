"""
fullscreen_wrapper.py - 使用 Blessed 库的全屏封装器
跨平台支持，无需 curses 或 windows-curses
"""

import os
import sys
import builtins
from blessed import Terminal
import importlib.util
from collections import deque
import threading
import queue
import time

# 原始函数备份
_original_print = builtins.print
_original_input = builtins.input

class FullScreenWrapper:
    def __init__(self, target_script):
        self.term = Terminal()
        self.target_script = target_script
        self.output_buffer = deque(maxlen=1000)  # 输出缓冲区
        self.input_buffer = []  # 输入缓冲区
        self.input_pos = 0  # 输入光标位置
        self.scroll_pos = 0  # 滚动位置
        self.prompt = "> "  # 输入提示符
        self.running = True
        self.input_queue = queue.Queue()
        self.output_queue = queue.Queue()
        
        # 重定向输入输出
        builtins.print = self.print_override
        builtins.input = self.input_override
        
        # 启动目标脚本线程
        self.script_thread = threading.Thread(target=self.run_script, daemon=True)
        self.script_thread.start()
    
    def print_override(self, *args, **kwargs):
        """重写 print 函数"""
        # 将输出转换为字符串
        sep = kwargs.get('sep', ' ')
        end = kwargs.get('end', '\n')
        text = sep.join(str(arg) for arg in args) + end
        
        # 添加到输出队列
        self.output_queue.put(text)
    
    def input_override(self, prompt=""):
        """重写 input 函数"""
        self.prompt = prompt
        self.input_buffer = []
        self.input_pos = 0
        self.input_queue.put(prompt)
        
        # 等待用户输入完成
        return self.input_queue.get()
    
    def run_script(self):
        """加载并运行目标脚本"""
        script_path = os.path.abspath(self.target_script)
        script_dir = os.path.dirname(script_path)
        script_name = os.path.basename(script_path).replace('.py', '')
        
        # 添加到系统路径
        if script_dir not in sys.path:
            sys.path.insert(0, script_dir)
        
        # 动态导入
        try:
            spec = importlib.util.spec_from_file_location(script_name, script_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            self.output_queue.put(f"Loaded script: {self.target_script}")
        except Exception as e:
            self.output_queue.put(f"Error loading script: {str(e)}")
            self.running = False
    
    def render(self):
        """渲染全屏界面"""
        # 清屏
        print(self.term.home + self.term.clear, end='')
        
        height, width = self.term.height, self.term.width
        
        # 显示标题
        title = f" Full-Screen Wrapper: {self.target_script} "
        title_pos = max(0, (width - len(title)) // 2)
        print(self.term.move(0, title_pos) + self.term.bold(title))
        
        # 显示输出内容
        output_start = 1
        output_end = height - 2
        
        # 计算可见行数
        visible_lines = output_end - output_start
        if visible_lines <= 0:
            return
        
        # 处理输出队列
        while not self.output_queue.empty():
            self.output_buffer.append(self.output_queue.get())
        
        # 显示输出缓冲区内容
        start_idx = max(0, len(self.output_buffer) - visible_lines - self.scroll_pos)
        end_idx = min(len(self.output_buffer), start_idx + visible_lines)
        
        for i in range(start_idx, end_idx):
            line = self.output_buffer[i]
            # 截断过长的行
            if len(line) > width:
                line = line[:width-1] + "…"
            print(self.term.move(output_start + i - start_idx, 0) + line)
        
        # 显示输入栏
        input_line = f"{self.prompt}{''.join(self.input_buffer)}"
        if len(input_line) > width:
            input_line = "…" + input_line[-width+1:]
        
        # 显示输入内容
        print(self.term.move(height - 1, 0) + 
              self.term.on_darkblue(self.term.white(input_line)))
        
        # 显示输入光标
        cursor_x = len(self.prompt) + self.input_pos
        if cursor_x < width:
            print(self.term.move(height - 1, cursor_x), end='')
        
        sys.stdout.flush()
    
    def handle_input(self):
        """处理键盘输入"""
        key = self.term.inkey(timeout=0.1)
        if not key:
            return
        
        if key.name == 'KEY_ENTER' or key == '\r' or key == '\n':
            # 返回输入内容
            input_str = ''.join(self.input_buffer)
            self.output_queue.put(f"{self.prompt}{input_str}")
            self.input_queue.put(input_str)
            self.input_buffer = []
            self.input_pos = 0
        elif key.name == 'KEY_BACKSPACE' or key == '\x7f':
            if self.input_buffer and self.input_pos > 0:
                del self.input_buffer[self.input_pos - 1]
                self.input_pos -= 1
        elif key.name == 'KEY_LEFT':
            self.input_pos = max(0, self.input_pos - 1)
        elif key.name == 'KEY_RIGHT':
            self.input_pos = min(len(self.input_buffer), self.input_pos + 1)
        elif key.name == 'KEY_UP':
            self.scroll_pos = min(len(self.output_buffer) - 1, self.scroll_pos + 1)
        elif key.name == 'KEY_DOWN':
            self.scroll_pos = max(0, self.scroll_pos - 1)
        elif key.name == 'KEY_ESCAPE' or key == '\x1b':
            self.running = False
        elif key.is_sequence:
            # 忽略其他特殊键
            pass
        else:
            # 插入字符
            self.input_buffer.insert(self.input_pos, key)
            self.input_pos += 1
    
    def run(self):
        """运行主循环"""
        with self.term.fullscreen(), self.term.hidden_cursor():
            while self.running and self.script_thread.is_alive():
                self.render()
                self.handle_input()
        
        # 恢复原始函数
        builtins.print = _original_print
        builtins.input = _original_input

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python fullscreen_wrapper.py <target_script.py>")
        sys.exit(1)
    
    target_script = sys.argv[1]
    
    # 创建并运行封装器
    wrapper = FullScreenWrapper(target_script)
    try:
        wrapper.run()
    except Exception as e:
        print(f"Error in wrapper: {str(e)}")
    finally:
        # 确保恢复原始函数
        builtins.print = _original_print
        builtins.input = _original_input