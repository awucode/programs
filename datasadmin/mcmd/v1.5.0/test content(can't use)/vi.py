# type:ignore
import windows_curses
from datetime import datetime
from io import StringIO
from types import ModuleType

class StringEditor:
    def __init__(self, stdscr, initial_content="", filename=None):
        """
        初始化字符串编辑器
        
        :param stdscr: curses标准窗口对象
        :param initial_content: 初始文本内容(字符串)
        :param filename: 可选的文件名(用于保存提示)
        """
        self.stdscr = stdscr
        self.filename = filename
        self.content = initial_content
        self.mode = "NORMAL"  # 模式：NORMAL, INSERT, COMMAND
        self.command = ""
        self.message = ""
        self.quit = False
        self.modified = False
        self.show_line_numbers = True
        
        # 初始化颜色
        curses.start_color()
        curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_BLUE)    # 状态栏
        curses.init_pair(2, curses.COLOR_YELLOW, curses.COLOR_BLACK)  # 命令模式
        curses.init_pair(3, curses.COLOR_GREEN, curses.COLOR_BLACK)   # 插入模式
        curses.init_pair(4, curses.COLOR_RED, curses.COLOR_BLACK)     # 错误消息
        curses.init_pair(5, curses.COLOR_CYAN, curses.COLOR_BLACK)    # 行号
        
        # 光标位置
        self.cursor_y, self.cursor_x = 0, 0
        self.scroll_y = 0
        
        # 确保内容不为空
        if not self.content.strip():
            self.content = ""
    
    def get_lines(self):
        """将内容字符串分割为行列表"""
        return self.content.split('\n') if self.content else [""]
    
    def set_content_from_lines(self, lines):
        """从行列表设置内容字符串"""
        self.content = '\n'.join(lines)
    
    def get_content(self):
        """获取当前编辑的内容字符串"""
        return self.content
    
    def display(self):
        # 清屏
        self.stdscr.clear()
        height, width = self.stdscr.getmaxyx()
        lines = self.get_lines()
        total_lines = len(lines)
        
        # 计算行号区域宽度
        line_num_width = len(str(total_lines)) + 2 if self.show_line_numbers else 0
        
        # 显示文本内容
        for i in range(height - 2):
            line_idx = self.scroll_y + i
            if line_idx < total_lines:
                line = lines[line_idx]
                
                # 显示行号
                if self.show_line_numbers:
                    line_num = str(line_idx + 1)
                    line_num_str = line_num.rjust(line_num_width - 1) + " "
                    self.stdscr.addstr(i, 0, line_num_str, curses.color_pair(5))
                
                # 截断过长的行
                if len(line) > width - line_num_width:
                    line = line[:width - line_num_width - 1] + "…"
                
                # 显示行内容
                self.stdscr.addstr(i, line_num_width, line)
        
        # 显示状态栏
        status_bar = f"String Editor | {self.filename or '[No Name]'}" + (" [+] " if self.modified else " ")
        status_bar += f"| {total_lines}L | {self.mode} mode"
        status_bar = status_bar.ljust(width)[:width]
        self.stdscr.addstr(height-2, 0, status_bar, curses.color_pair(1))
        
        # 显示命令/消息
        if self.mode == "COMMAND":
            cmd = ":" + self.command
            self.stdscr.addstr(height-1, 0, cmd, curses.color_pair(2))
        elif self.message:
            self.stdscr.addstr(height-1, 0, self.message, curses.color_pair(4))
        else:
            help_text = "i:插入  ESC:退出插入  :命令  w:保存  q:退出  n:行号"
            self.stdscr.addstr(height-1, 0, help_text[:width])
        
        # 设置光标位置
        if self.mode != "COMMAND":
            try:
                line_num_width = len(str(total_lines)) + 2 if self.show_line_numbers else 0
                current_line = lines[self.cursor_y] if self.cursor_y < total_lines else ""
                cursor_x = min(self.cursor_x, len(current_line))
                
                self.stdscr.move(
                    min(self.cursor_y - self.scroll_y, height - 3),
                    line_num_width + min(cursor_x, width - line_num_width - 1)
                )
            except:
                pass
        
        # 刷新屏幕
        self.stdscr.refresh()
    
    def handle_normal_mode(self, key):
        lines = self.get_lines()
        total_lines = len(lines)
        
        # 移动光标
        if key == curses.KEY_UP:
            self.cursor_y = max(0, self.cursor_y - 1)
            if self.cursor_y < total_lines:
                self.cursor_x = min(self.cursor_x, len(lines[self.cursor_y]))
        elif key == curses.KEY_DOWN:
            self.cursor_y = min(total_lines - 1, self.cursor_y + 1)
            if self.cursor_y < total_lines:
                self.cursor_x = min(self.cursor_x, len(lines[self.cursor_y]))
        elif key == curses.KEY_LEFT:
            if self.cursor_x > 0:
                self.cursor_x -= 1
            elif self.cursor_y > 0:
                self.cursor_y -= 1
                self.cursor_x = len(lines[self.cursor_y]) if self.cursor_y < total_lines else 0
        elif key == curses.KEY_RIGHT:
            if self.cursor_y < total_lines:
                current_line_len = len(lines[self.cursor_y])
                if self.cursor_x < current_line_len:
                    self.cursor_x += 1
                elif self.cursor_y < total_lines - 1:
                    self.cursor_y += 1
                    self.cursor_x = 0
        
        # 模式切换
        elif key == ord('i'):
            self.mode = "INSERT"
        elif key == ord('a'):
            self.mode = "INSERT"
            if self.cursor_y < total_lines:
                self.cursor_x = min(self.cursor_x + 1, len(lines[self.cursor_y]))
        elif key == ord('o'):
            # 在下方插入新行
            if total_lines == 0:
                lines.append("")
                self.cursor_y = 0
            else:
                new_line = ""
                if self.cursor_y < total_lines:
                    current_line = lines[self.cursor_y]
                    new_line = current_line[self.cursor_x:]
                    lines[self.cursor_y] = current_line[:self.cursor_x]
                
                lines.insert(self.cursor_y + 1, new_line)
                self.cursor_y += 1
                self.cursor_x = 0
            self.set_content_from_lines(lines)
            self.modified = True
            self.mode = "INSERT"
        elif key == ord('x'):
            # 删除字符
            if self.cursor_y < total_lines:
                current_line = lines[self.cursor_y]
                if self.cursor_x < len(current_line):
                    new_line = current_line[:self.cursor_x] + current_line[self.cursor_x+1:]
                    lines[self.cursor_y] = new_line
                    self.set_content_from_lines(lines)
                    self.modified = True
        
        # 行号显示开关
        elif key == ord('n'):
            self.show_line_numbers = not self.show_line_numbers
        
        # 命令模式
        elif key == ord(':'):
            self.mode = "COMMAND"
            self.command = ""
        
        # 退出
        elif key == ord('q'):
            if self.modified:
                self.message = "Error: 有未保存的更改 (使用 :q! 强制退出)"
            else:
                self.quit = True
        
        # 滚动
        height, _ = self.stdscr.getmaxyx()
        if self.cursor_y < self.scroll_y:
            self.scroll_y = self.cursor_y
        elif self.cursor_y >= self.scroll_y + height - 2:
            self.scroll_y = self.cursor_y - height + 3
    
    def handle_insert_mode(self, key):
        lines = self.get_lines()
        total_lines = len(lines)
        
        if key == 27:  # ESC
            self.mode = "NORMAL"
            return
        
        if total_lines == 0:
            lines.append("")
            total_lines = 1
            self.cursor_y = 0
            self.cursor_x = 0
        
        current_line = lines[self.cursor_y]
        
        if key == curses.KEY_BACKSPACE or key == 127:
            # 退格删除
            if self.cursor_x > 0:
                new_line = current_line[:self.cursor_x-1] + current_line[self.cursor_x:]
                lines[self.cursor_y] = new_line
                self.cursor_x -= 1
                self.modified = True
            elif self.cursor_y > 0:
                # 合并行
                prev_line = lines[self.cursor_y-1]
                new_line = prev_line + current_line
                lines[self.cursor_y-1] = new_line
                del lines[self.cursor_y]
                self.cursor_y -= 1
                self.cursor_x = len(prev_line)
                self.modified = True
            self.set_content_from_lines(lines)
        elif key == curses.KEY_ENTER or key == 10:
            # 换行
            new_line = current_line[self.cursor_x:]
            lines[self.cursor_y] = current_line[:self.cursor_x]
            lines.insert(self.cursor_y + 1, new_line)
            self.cursor_y += 1
            self.cursor_x = 0
            self.set_content_from_lines(lines)
            self.modified = True
        elif key < 256 and chr(key).isprintable():
            # 插入字符
            new_line = current_line[:self.cursor_x] + chr(key) + current_line[self.cursor_x:]
            lines[self.cursor_y] = new_line
            self.cursor_x += 1
            self.set_content_from_lines(lines)
            self.modified = True
    
    def handle_command_mode(self, key):
        if key == curses.KEY_ENTER or key == 10:
            # 执行命令
            if self.command == "w" or self.command.startswith("w "):
                self.message = "保存成功 (内容已返回)"
                self.modified = False
            elif self.command == "q":
                if self.modified:
                    self.message = "Error: 有未保存的更改 (使用 :q! 强制退出)"
                else:
                    self.quit = True
            elif self.command == "wq":
                self.message = "保存并退出 (内容已返回)"
                self.modified = False
                self.quit = True
            elif self.command == "q!":
                self.quit = True
            elif self.command == "set nu":
                self.show_line_numbers = True
            elif self.command == "set nonu":
                self.show_line_numbers = False
            elif self.command == "":
                pass
            else:
                self.message = f"未知命令: {self.command}"
            
            # 重置命令模式
            self.mode = "NORMAL"
            self.command = ""
        elif key == 27:  # ESC
            self.mode = "NORMAL"
            self.command = ""
        elif key == curses.KEY_BACKSPACE or key == 127:
            if self.command:
                self.command = self.command[:-1]
        elif key < 256 and chr(key).isprintable():
            self.command += chr(key)
    
    def run(self):
        """运行编辑器，返回编辑后的内容"""
        # 设置curses
        curses.cbreak()
        curses.noecho()
        self.stdscr.keypad(True)
        curses.curs_set(1)  # 显示光标
        
        # 运行编辑循环
        while not self.quit:
            self.display()
            key = self.stdscr.getch()
            
            if self.mode == "NORMAL":
                self.handle_normal_mode(key)
            elif self.mode == "INSERT":
                self.handle_insert_mode(key)
            elif self.mode == "COMMAND":
                self.handle_command_mode(key)
        
        # 清理并返回内容
        curses.nocbreak()
        self.stdscr.keypad(False)
        curses.echo()
        curses.endwin()
        
        return self.content


def edit_string(initial_content="", filename=None):
    """
    编辑字符串的入口函数
    
    :param initial_content: 初始字符串内容
    :param filename: 可选的文件名(用于状态栏显示)
    :return: 编辑后的字符串内容
    """
    try:
        # 使用curses包装器运行编辑器
        return curses.wrapper(lambda stdscr: StringEditor(stdscr, initial_content, filename).run())
    except Exception as e:
        print(f"编辑器错误: {str(e)}")
        return initial_content


# 测试用例
def runvi(packages:ModuleType):
    name=input("File name:")
    file = packages.find(name,packages.nowpath)
    data=file.data
    file.data=edit_string(data,name)

def help():
    return {"vi":"Run vi_editor"}
# type:ignore
codes={"vi":runvi,"help":help}