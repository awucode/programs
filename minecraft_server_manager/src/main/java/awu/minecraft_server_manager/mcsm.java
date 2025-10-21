package awu.minecraft_server_manager;

import javax.swing.*;
import java.awt.*;
import java.awt.event.*;
import java.util.*;
import java.nio.file.*;

import java.io.*;
//import java.nio.file.*;
//import java.util.*;

class ServerConfig {
    Path filePath;

    public ServerConfig(Path filePath) {
        this.filePath = filePath;
    }

    public Map<String, String> readServerProperties() throws IOException {
        Map<String, String> config = new LinkedHashMap<>();

        // 读取文件所有行
        java.util.List<String> lines = Files.readAllLines(filePath);

        for (String line : lines) { // 跳过注释和空行
            if (line.trim().isEmpty() || line.trim().startsWith("#")) {
                continue;
            }

            // 分割键值对
            String[] parts = line.split("=", 2);
            if (parts.length == 2) {
                config.put(parts[0].trim(), parts[1].trim());
            }
        }

        return config;
    }

    public void writeServerProperties(Map<String, String> config) throws IOException {
        java.util.List<String> lines = new ArrayList<String>();
        for (String key : config.keySet()) {

            String value = config.get(key);
            lines.add(key + "=" + value);
        }
        Files.write(filePath, lines, StandardOpenOption.TRUNCATE_EXISTING);
    }
}

/*
 * public Map<String, String> readServerProperties(Path filePath) throws
 * IOException {
 * Map<String, String> config = new LinkedHashMap<>();
 * 
 * // 读取文件所有行
 * java.util.List<String> lines = Files.readAllLines(filePath);
 * 
 * for (String line : lines) {
 * // 跳过注释和空行
 * if (line.trim().isEmpty() || line.trim().startsWith("#")) {
 * continue;
 * }
 * 
 * // 分割键值对
 * String[] parts = line.split("=", 2);
 * if (parts.length == 2) {
 * config.put(parts[0].trim(), parts[1].trim());
 * }
 * }
 * 
 * return config;
 * }
 */

class Server {
    public String name;
    public Path filePath;
    public Path configPath;
    public ServerConfig serverConfig;
    public Map<String, String> config;
    Boolean settingsOpen = false;
    JFrame settingsFrame = new JFrame(name + " Settings");
    JPanel settingsPanel = new JPanel();
    JTextField serverNameField = new JTextField(name);
    JButton saveButton = new JButton("Save");
    Server tempServer = this;

    public Server(String filePath) {
        this.filePath = Paths.get(filePath);
        this.configPath = Paths.get(filePath + "\\server.properties");
        this.serverConfig = new ServerConfig(configPath);
        try {
            config = serverConfig.readServerProperties();
        } catch (IOException e) {
            e.printStackTrace();
        }
        this.name = config.get("motd");
        saveButton.addActionListener(new ActionListener() {
            public void actionPerformed(ActionEvent event) {
                Save();
                System.out.println("button clicked: Save");
            }
        });
        settingsFrame.addWindowListener(new WindowAdapter() {
            public void windowClosing(WindowEvent event) {
                Save();
            }
        });
    }

    private void Save() {
        String tempname1 = serverNameField.getText();
        if (isValidName(tempname1)) {
            String tempname2 = name;
            name = tempname1;
            mcsm.servers.remove(tempname2);
            mcsm.servers.put(name, tempServer);
            mcsm.updateServerList();

        } else {
            JOptionPane.showMessageDialog(settingsFrame, "Invalid server name!");
        }
        settingsFrame.dispose();
        mcsm.frame.setVisible(true);
        settingsOpen = false;
        config.put("motd", name);
        try {
            serverConfig.writeServerProperties(config);
        } catch (IOException e) {
            e.printStackTrace();
        }
        System.out.println("Save");
    }

    private boolean isValidName(String name) {
        if (name.equals("")) {
            return false;
        }
        for (String serverName : mcsm.servers.keySet()) {
            if (serverName.equals(name)) {
                return false;
            }
        }
        return true;
    }

    public void openSettings() {
        if (settingsOpen) {
            return;
        }
        settingsOpen = true;
        serverNameField = new JTextField(name);
        tempServer = this;

        settingsPanel.removeAll();
        settingsPanel.add(new JLabel("Server Name:"));
        settingsPanel.add(serverNameField);
        settingsPanel.add(saveButton);
        settingsFrame.setContentPane(settingsPanel);
        // JButton button = new JButton("Back");
        /*
         * button.addActionListener(new ActionListener() {
         * public void actionPerformed(ActionEvent event) {
         * settingsFrame.dispose();
         * mcsm.frame.setVisible(true);
         * }
         * });
         */
        // settingsPanel.add(button);
        settingsFrame.pack();
        settingsFrame.setLocationRelativeTo(null);
        settingsFrame.setVisible(true);
    }
}

public class mcsm {
    static Map<String, Server> servers = new LinkedHashMap<String, Server>();
    static JFrame frame;
    static JPanel panel = new JPanel();
    static JPanel serverPanel = new JPanel();
    static JPanel toolPanel = new JPanel();
    static JScrollPane serverList = new JScrollPane();

    public static void addServer(String filePath) {
        Server server = new Server(filePath);
        servers.put(server.name, server);
        updateServerList();
    }

    public static void main(String[] args) {
        addServer("C:\\Users\\72921\\Desktop\\mc");

        frame = new JFrame("Minecraft Server Manager");
        serverPanel.setLayout(new BoxLayout(serverPanel, BoxLayout.Y_AXIS));
        updateServerList();

        panel.setLayout(new GridBagLayout());
        panel.add(toolPanel, new GridBagConstraints(1, 0, 1, 1, 1.0, 1.0, GridBagConstraints.CENTER,
                GridBagConstraints.BOTH, new Insets(5, 5, 5, 5), 0, 0));
        panel.add(serverList, new GridBagConstraints(0, 0, 1, 1, 1.0, 1.0, GridBagConstraints.CENTER,
                GridBagConstraints.BOTH, new Insets(5, 5, 5, 5), 0, 0));
        frame.setContentPane(panel);
        frame.pack();
        frame.setLocationRelativeTo(null);
        frame.setVisible(true);
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setSize(500, 500);
    }

    public static void updateServerList() {
        serverPanel.removeAll();
        // int width = serverPanel.getWidth();
        for (String serverName : servers.keySet()) {
            // Server server = servers.get(serverName);
            JButton button = new JButton(serverName);
            button.addActionListener(new ActionListener() {
                public void actionPerformed(ActionEvent event) {
                    String serverName = ((JButton) event.getSource()).getText();
                    servers.get(serverName).openSettings();
                }
            });
            // button.setMinimumSize(new Dimension(1000, 20));
            // button.setMaximumSize(new Dimension(width, 20));
            System.out.println(serverName);
            serverPanel.add(button);
        }
        serverList.setViewportView(serverPanel);

    }
}