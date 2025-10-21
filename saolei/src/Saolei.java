import java.awt.*;
import java.awt.event.*;
import java.util.*;
import javax.swing.*;
import java.util.Timer;
import java.util.TimerTask;

public class Saolei {
    static Game game;
    public static void main(String[] args) throws Exception {
        // System.out.println("Hello, World!");
        game = new Game();
        game.run();
    }

    static String cari(String str) {
        game.timer.cancel();
        game.timerun = false;
        return str;
    }
}

class Game {
    JFrame frame = new JFrame("Saolei");
    JPanel panel = new JPanel();
    JPanel uipanel = new JPanel();
    JPanel buttonpanel = new JPanel();
    JPanel labelpanel = new JPanel();
    JPanel uibtnpanel = new JPanel();
    Random rand = new Random();
    ArrayList<String>  s = new ArrayList<String>();
    JButton[][] buttons = new JButton[5][5];
    JButton restartButton = new JButton("Restart");
    JButton exitButton = new JButton("Exit");
    JLabel label = new JLabel("Time : 0");
    JLabel leicl = new JLabel("Lei Count : 5");
    TimerTask task = new TimeClock();
    Timer timer = new Timer();
    boolean timerun = false;
    int time,leic=5;


    final int WIDTH = 500;
    final int HEIGHT = 500;
    final Color BG_COLOR = new Color(250, 250, 250);
    final Color BUTTON_COLOR = new Color(30, 136, 229);
    final Color BUTTON_HOVER = new Color(66, 165, 245);
    final Color TEXT_COLOR = new Color(33, 33, 33);
    final Color PANEL_COLOR = new Color(255, 255, 255);
    final Font LABEL_FONT = new Font("Segoe UI", Font.BOLD, 18);
    final Font BUTTON_FONT = new Font("Segoe UI", Font.PLAIN, 14);
    final Font GAME_FONT = new Font("Segoe UI", Font.BOLD, 18);

    public void run() {
        // Modern UI styling
        frame.getContentPane().setBackground(BG_COLOR);
        panel.setBackground(PANEL_COLOR);
        panel.setBorder(BorderFactory.createEmptyBorder(10, 10, 10, 10));
        uipanel.setBackground(PANEL_COLOR);
        buttonpanel.setBackground(PANEL_COLOR);
        labelpanel.setBackground(PANEL_COLOR);
        uibtnpanel.setBackground(PANEL_COLOR);
        
        // Add shadow effect to main panel
        panel.setBorder(BorderFactory.createCompoundBorder(
            BorderFactory.createLineBorder(new Color(230, 230, 230)),
            BorderFactory.createEmptyBorder(5, 5, 5, 5)
        ));
        
        // Style labels
        label.setFont(LABEL_FONT);
        label.setForeground(TEXT_COLOR);
        leicl.setFont(LABEL_FONT);
        leicl.setForeground(TEXT_COLOR);
        
        // Modern button styling
        restartButton.setBackground(BUTTON_COLOR);
        restartButton.setForeground(Color.WHITE);
        restartButton.setFont(BUTTON_FONT);
        restartButton.setFocusPainted(false);
        restartButton.setBorder(BorderFactory.createCompoundBorder(
            BorderFactory.createEmptyBorder(8, 20, 8, 20),
            BorderFactory.createLineBorder(new Color(21, 101, 192), 1)
        ));
        
        exitButton.setBackground(BUTTON_COLOR);
        exitButton.setForeground(Color.WHITE);
        exitButton.setFont(BUTTON_FONT);
        exitButton.setFocusPainted(false);
        exitButton.setBorder(BorderFactory.createCompoundBorder(
            BorderFactory.createEmptyBorder(8, 20, 8, 20),
            BorderFactory.createLineBorder(new Color(21, 101, 192), 1)
        ));
        
        // Add hover effects
        restartButton.addMouseListener(new java.awt.event.MouseAdapter() {
            public void mouseEntered(java.awt.event.MouseEvent evt) {
                restartButton.setBackground(BUTTON_HOVER);
            }
            public void mouseExited(java.awt.event.MouseEvent evt) {
                restartButton.setBackground(BUTTON_COLOR);
            }
        });
        
        exitButton.addMouseListener(new java.awt.event.MouseAdapter() {
            public void mouseEntered(java.awt.event.MouseEvent evt) {
                exitButton.setBackground(BUTTON_HOVER);
            }
            public void mouseExited(java.awt.event.MouseEvent evt) {
                exitButton.setBackground(BUTTON_COLOR);
            }
        });

        initstr();
        initbuttons();
        restartButton.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                restart();
            }
        });
        exitButton.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                exit();
            }
        });
        panel.setLayout(new GridLayout(2, 1));
        uipanel.setLayout(new GridLayout(2,1));
        uibtnpanel.setLayout(new GridLayout(1,2));
        labelpanel.setLayout(new GridLayout(1,2));
        uipanel.add(labelpanel);
        uipanel.add(uibtnpanel);
        uibtnpanel.add(restartButton);
        uibtnpanel.add(exitButton);
        labelpanel.add(label);
        labelpanel.add(leicl);
        buttonpanel.setLayout(new GridLayout(5, 5));
        frame.add(panel);
        panel.add(uipanel);
        panel.add(buttonpanel);

        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setSize(450, 550);
        frame.setMinimumSize(new Dimension(450, 550));
        frame.setLocationRelativeTo(null); // Center the window
        
        // Modern window styling
        try {
            UIManager.setLookAndFeel(UIManager.getSystemLookAndFeelClassName());
            SwingUtilities.updateComponentTreeUI(frame);
        } catch (Exception e) {
            e.printStackTrace();
        }
        
        frame.setVisible(true);
    }

    void initstr() {
        for (int i = 0; i < 25; i++) {
            if (i < 5) {
                this.s.add("@");
            } else {
                this.s.add("_");
            }
        }
    }

    void initbuttons() {
        buttonpanel.removeAll();
        buttonpanel.setBorder(BorderFactory.createEmptyBorder(10, 10, 10, 10));
        for (int i = 0; i < 5; i++) {
            for (int j = 0; j < 5; j++) {
                int index = rand.nextInt(s.size());
                buttons[i][j] = new JButton();
                buttons[i][j].addMouseListener(new ButtonListener());
                buttons[i][j].setActionCommand(s.get(index));
                
                // Modern game button styling
                buttons[i][j].setFont(GAME_FONT);
                buttons[i][j].setFocusPainted(false);
                buttons[i][j].setBorder(BorderFactory.createEmptyBorder(10, 10, 10, 10));
                buttons[i][j].setBackground(new Color(245, 245, 245));
                buttons[i][j].setOpaque(true);
                buttons[i][j].setPreferredSize(new Dimension(60, 60));
                
                // Add hover effect
                final JButton btn = buttons[i][j];
                buttons[i][j].addMouseListener(new java.awt.event.MouseAdapter() {
                    public void mouseEntered(java.awt.event.MouseEvent evt) {
                        btn.setBackground(new Color(230, 230, 230));
                    }
                    public void mouseExited(java.awt.event.MouseEvent evt) {
                        btn.setBackground(new Color(245, 245, 245));
                    }
                });
                
                buttonpanel.add(buttons[i][j]);
                s.remove(index);
            }
        }
        buttonpanel.revalidate();
        buttonpanel.repaint();
    }

    void exit() {
        frame.dispose();
        System.exit(0);
    }

    int buttoncount(JButton button) {
        boolean found = false;
        int i = 0, j = 0, c = 0;
        for (i = 0; i < 5 && !found; ++i) {
            for (j = 0; j < 5 && !found; ++j) {
                if(buttons[i][j]==button) {
                    // System.out.println("found " + i + " " + j);
                    found = true;
                }
            }
        }
        c = count(i-1, j-1);

        return c;
    }

    int count(int i, int j) {
        //System.out.println("counting " + i + " " + j);
        int count = 0;

        for (int ki = i - 1; ki <= i + 1; ki++) {
            for (int kj = j - 1; kj <= j + 1; kj++) {
                if (isboom(ki, kj)) {
                    count++;
                }
                // System.out.println(ki + " " + kj);
            }
        }
        return count;
    }

    boolean isboom(int i, int j) {
        if (i < 0 || i > 4 || j < 0 || j > 4) {
            //System.out.println("out of bounds");
            return false;
        } else {
            //System.out.println("in bounds");  
            return buttons[i][j].getActionCommand().equals("@");
        }
    }

    void restart() {
        initstr();
        initbuttons();
        timer.cancel();
        timerun = false;
        label.setText("Time : 0");
    }

    void leicount() {
        int count = 0;
        for (int i = 0; i < 5; i++) {
            for (int j = 0; j < 5; j++) {
                if (buttons[i][j].getActionCommand().equals("@") && !buttons[i][j].getText().equals("P")) {
                    count++;
                }
            }
        }
        if (count == 0) {
            _win();
        }
    }

    void _win() {
        label.setText(Saolei.cari("You win!"));
    }
}

class ButtonListener implements MouseListener {
    @Override
    public void mouseClicked(MouseEvent e) {
        if (!Saolei.game.timerun){
            Saolei.game.task = new TimeClock();
            Saolei.game.timer = new Timer();
            Saolei.game.time = (int) (System.currentTimeMillis() / 1000);
            Saolei.game.timer.schedule(Saolei.game.task, 0, 1000);
            Saolei.game.timerun = true;
            Saolei.game.label.setText("Time : 0");
        }
        JButton button = (JButton) e.getSource();
        String actionCommand = button.getActionCommand(),text = "";
        if(e.getButton() == MouseEvent.BUTTON1){
            _leftmouse(button, actionCommand, text);
        } else if(e.getButton() == MouseEvent.BUTTON3){
            _rightmouse(button, actionCommand, text);
        }
        Saolei.game.leicount();
    }

    @Override
    public void mousePressed(MouseEvent e) {
        // TODO: Implement this method
    }

    @Override
    public void mouseReleased(MouseEvent e) {
        // TODO: Implement this method
    }

    @Override
    public void mouseEntered(MouseEvent e) {
        // TODO: Implement this method
    }

    @Override
    public void mouseExited(MouseEvent e) {
        // TODO: Implement this method
    }

    void _leftmouse(JButton button, String actionCommand, String text) {
        //System.out.println("Button " + (actionCommand.equals("_")?"happy":Saolei.cari("boom!")) + " clicked");
        if(!(actionCommand.equals("") || button.getText().equals("P"))){
            text = actionCommand.equals("_")? Integer.toString(Saolei.game.buttoncount(button)) : Saolei.cari("@");
            button.setText(text);
            button.setActionCommand("");
            
            // Modern button styling based on content
            if (text.equals("@")) {
                button.setBackground(new Color(239, 83, 80)); // Modern red for mines
                button.setForeground(Color.WHITE);
            } else if (!text.isEmpty()) {
                button.setBackground(new Color(236, 239, 241)); // Light gray for numbers
                // Modern color palette for numbers
                int num = Integer.parseInt(text);
                Color[] numColors = {
                    new Color(30, 136, 229),  // 1 - Modern blue
                    new Color(67, 160, 71),   // 2 - Modern green
                    new Color(239, 83, 80),    // 3 - Modern red
                    new Color(94, 53, 177),    // 4 - Modern purple
                    new Color(244, 81, 30),    // 5 - Modern orange
                    new Color(0, 150, 136),    // 6 - Modern teal
                    new Color(33, 33, 33),     // 7 - Dark gray
                    new Color(117, 117, 117)   // 8 - Medium gray
                };
                if (num > 0 && num <= 8) {
                    button.setForeground(numColors[num-1]);
                }
            }
        }
    }

    void _rightmouse(JButton button, String actionCommand, String text) {
        if(!actionCommand.equals("")){
            if(!button.getText().equals("P")){
                button.setText("P");
                Saolei.game.leic -= (actionCommand.equals("@")?1:0);
                Saolei.game.leicl.setText("Lei Count : " + Saolei.game.leic);
                //button.setActionCommand("P");

            } else {
                button.setText("");
                //button.setActionCommand("");
            }
        }
    }
}

class TimeClock extends TimerTask {
    @Override
    public void run() {
        Saolei.game.label.setText("Time : " + (int) (System.currentTimeMillis() / 1000 - Saolei.game.time));
    }
}