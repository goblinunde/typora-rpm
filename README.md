# fedora 软件测试转换打包

安装包为deb安装包,测试的最高支持版本为`typora_1.9.3_amd64.deb`

https://downloads.typora.io/linux/typora_1.9.3_amd64.deb

```
下载地址: https://downloads.typora.io/linux/typora_1.9.3_amd64.deb
```

然后需要用aline进行包的转义使用 Alien 工具转换 (成功率中等)

`alien` 可以尝试将 `.deb` 转换为 `.rpm`，但有时会因为依赖项名称不一致而失败。

1. **安装 Alien：**

   Bash

   ```
   sudo dnf install alien -y
   ```

2. **转换格式：**

   Bash

   ```
   sudo alien -r your_package.deb
   ```

3. **安装生成的 RPM：**

   Bash

   ```
   sudo dnf install ./your_package.rpm
   ```

------

## 转义Typora的过程

### 第一个转义出错

```
❯ sudo alien --to-rpm --scripts --keep-version --verbose ./typora_1.9.3_amd64.deb
[sudo] password for yyt: 
	dpkg-deb --info './typora_1.9.3_amd64.deb' control 2>/dev/null
	dpkg-deb --info './typora_1.9.3_amd64.deb' control 2>/dev/null
	dpkg-deb --info './typora_1.9.3_amd64.deb' conffiles 2>/dev/null
	dpkg-deb --fsys-tarfile './typora_1.9.3_amd64.deb' | tar tf -
	dpkg-deb --info './typora_1.9.3_amd64.deb' postinst 2>/dev/null
	dpkg-deb --info './typora_1.9.3_amd64.deb' postrm 2>/dev/null
	dpkg-deb --info './typora_1.9.3_amd64.deb' preinst 2>/dev/null
	dpkg-deb --info './typora_1.9.3_amd64.deb' prerm 2>/dev/null
	mkdir typora-1.9.3
	chmod 755 typora-1.9.3
	dpkg-deb -x ./typora_1.9.3_amd64.deb typora-1.9.3
	rpm --showrc
	cd typora-1.9.3; rpmbuild --buildroot='/home/yyt/Downloads/deb/typora-1.9.3' -bb --target x86_64 'typora-1.9.3-1.spec' 2>&1
typora-1.9.3-1.x86_64.rpm generated
	find typora-1.9.3 -type d -exec chmod 755 {} ;
	rm -rf typora-1.9.3

❯ sudo dnf install ./typora-1.9.3-1.x86_64.rpm
Updating and loading repositories:
Repositories loaded.
Package                                              Arch         Version                                               Repository                        Size
Installing:
 typora                                              x86_64       1.9.3-1                                               @commandline                 329.5 MiB

Transaction Summary:
 Installing:         1 package

Total size of inbound packages is 96 MiB. Need to download 0 B.
After this operation, 329 MiB extra will be used (install 329 MiB, remove 0 B).
Is this ok [y/N]: y
Running transaction
Transaction failed: Rpm transaction failed.
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
  - file /usr from install of typora-1.9.3-1.x86_64 conflicts with file from package filesystem-3.18-50.fc43.x86_64
  - file /usr/bin from install of typora-1.9.3-1.x86_64 conflicts with file from package filesystem-3.18-50.fc43.x86_64
  - file /usr/share from install of typora-1.9.3-1.x86_64 conflicts with file from package filesystem-3.18-50.fc43.x86_64
  - file /usr/share/applications from install of typora-1.9.3-1.x86_64 conflicts with file from package filesystem-3.18-50.fc43.x86_64
  - file /usr/share/doc from install of typora-1.9.3-1.x86_64 conflicts with file from package filesystem-3.18-50.fc43.x86_64
  - file /usr/share/icons from install of typora-1.9.3-1.x86_64 conflicts with file from package filesystem-3.18-50.fc43.x86_64
  - file /usr/share/icons/hicolor from install of typora-1.9.3-1.x86_64 conflicts with file from package hicolor-icon-theme-0.18-2.fc43.noarch
  - file /usr/share/icons/hicolor/128x128 from install of typora-1.9.3-1.x86_64 conflicts with file from package hicolor-icon-theme-0.18-2.fc43.noarch
  - file /usr/share/icons/hicolor/128x128/apps from install of typora-1.9.3-1.x86_64 conflicts with file from package hicolor-icon-theme-0.18-2.fc43.noarch
  - file /usr/share/icons/hicolor/256x256 from install of typora-1.9.3-1.x86_64 conflicts with file from package hicolor-icon-theme-0.18-2.fc43.noarch
  - file /usr/share/icons/hicolor/256x256/apps from install of typora-1.9.3-1.x86_64 conflicts with file from package hicolor-icon-theme-0.18-2.fc43.noarch
  - file /usr/share/icons/hicolor/32x32 from install of typora-1.9.3-1.x86_64 conflicts with file from package hicolor-icon-theme-0.18-2.fc43.noarch
  - file /usr/share/icons/hicolor/32x32/apps from install of typora-1.9.3-1.x86_64 conflicts with file from package hicolor-icon-theme-0.18-2.fc43.noarch
  - file /usr/share/icons/hicolor/64x64 from install of typora-1.9.3-1.x86_64 conflicts with file from package hicolor-icon-theme-0.18-2.fc43.noarch
  - file /usr/share/icons/hicolor/64x64/apps from install of typora-1.9.3-1.x86_64 conflicts with file from package hicolor-icon-theme-0.18-2.fc43.noarch
  - file /usr/share/icons/hicolor from install of typora-1.9.3-1.x86_64 conflicts with file from package fedora-logos-42.0.1-2.fc43.noarch
  - file /usr/share/icons/hicolor/256x256 from install of typora-1.9.3-1.x86_64 conflicts with file from package fedora-logos-42.0.1-2.fc43.noarch
  - file /usr/share/icons/hicolor/256x256/apps from install of typora-1.9.3-1.x86_64 conflicts with file from package fedora-logos-42.0.1-2.fc43.noarch
  - file /usr/share/icons/hicolor/32x32 from install of typora-1.9.3-1.x86_64 conflicts with file from package fedora-logos-42.0.1-2.fc43.noarch
  - file /usr/share/icons/hicolor/32x32/apps from install of typora-1.9.3-1.x86_64 conflicts with file from package fedora-logos-42.0.1-2.fc43.noarch
  - file /usr from install of typora-1.9.3-1.x86_64 conflicts with file from package roxybrowser-3.6.6-2.x86_64
  - file /usr/share from install of typora-1.9.3-1.x86_64 conflicts with file from package roxybrowser-3.6.6-2.x86_64
  - file /usr/share/applications from install of typora-1.9.3-1.x86_64 conflicts with file from package roxybrowser-3.6.6-2.x86_64
  - file /usr/share/doc from install of typora-1.9.3-1.x86_64 conflicts with file from package roxybrowser-3.6.6-2.x86_64
  - file /usr/share/icons from install of typora-1.9.3-1.x86_64 conflicts with file from package roxybrowser-3.6.6-2.x86_64
  - file /usr/share/icons/hicolor from install of typora-1.9.3-1.x86_64 conflicts with file from package roxybrowser-3.6.6-2.x86_64
  - file /usr/share/icons/hicolor/128x128 from install of typora-1.9.3-1.x86_64 conflicts with file from package roxybrowser-3.6.6-2.x86_64
  - file /usr/share/icons/hicolor/128x128/apps from install of typora-1.9.3-1.x86_64 conflicts with file from package roxybrowser-3.6.6-2.x86_64
  - file /usr/share/icons/hicolor/256x256 from install of typora-1.9.3-1.x86_64 conflicts with file from package roxybrowser-3.6.6-2.x86_64
  - file /usr/share/icons/hicolor/256x256/apps from install of typora-1.9.3-1.x86_64 conflicts with file from package roxybrowser-3.6.6-2.x86_64
  - file /usr/share/icons/hicolor/32x32 from install of typora-1.9.3-1.x86_64 conflicts with file from package roxybrowser-3.6.6-2.x86_64
  - file /usr/share/icons/hicolor/32x32/apps from install of typora-1.9.3-1.x86_64 conflicts with file from package roxybrowser-3.6.6-2.x86_64
  - file /usr/share/icons/hicolor/64x64 from install of typora-1.9.3-1.x86_64 conflicts with file from package roxybrowser-3.6.6-2.x86_64
  - file /usr/share/icons/hicolor/64x64/apps from install of typora-1.9.3-1.x86_64 conflicts with file from package roxybrowser-3.6.6-2.x86_64
```

### 报错原因分析

这个错误（`conflicts with file from package filesystem...`）非常典型。 原因在于：`alien` 在转换包时，错误地把一些**系统级目录**（如 `/usr`, `/usr/bin`, `/usr/share/icons`）也宣称为这个 Typora 包所拥有的。在 Fedora 的安全策略下，`dnf` 绝不允许一个普通软件去“拥有”这些由系统核心包（`filesystem`）管理的根目录。

------

## 解决方案

### 方法 1：使用 `--generated` 参数手动修复 (最硬核)

我们需要让 `alien` 生成构建脚本，我们手动把那些冲突的目录从“拥有列表”里删掉。

1. **生成构建目录：**

   Bash

   ```
   sudo alien -r -g ./typora_1.9.3_amd64.deb
   ```

2. **进入生成的目录：**

   Bash

   ```
   cd typora-1.9.3/
   ```

3. **修改 spec 文件：** 你会看到一个 `typora-1.9.3-2.spec` 文件。打开它：

   Bash

   ```
   nano typora-1.9.3-2.spec
   ```

4. **找到 `%files` 部分：** 在文件末尾，你会看到一堆以 `%dir` 开头的行。 **删除掉**指向系统公共目录的行，比如：

   - `%dir "/" `
   - `%dir "/usr/"`
   - `%dir "/usr/bin/"`
   - `%dir "/usr/share/"`
   - `%dir "/usr/share/applications/"`
   - (总之，只留下和 `typora` 相关的路径)

5. **重新打包：**

   Bash

   ```
   rpmbuild -bb typora-1.9.3-2.spec --buildroot $(pwd)
   ```

6. **安装新生成的 RPM。*

   

原本`spec` 文件的核心问题在于它试图“拥有” Linux 系统的根目录和公共目录（如 `/usr`、`/usr/bin` 等）。在 Fedora 中，这些目录属于 `filesystem` 包，任何其他包尝试声明所有权都会导致冲突。

已经为你精简并修正了 `%files` 部分。这个版本只包含 Typora 独有的文件和文件夹。

### 修改后的 Typora.spec

请将你目录下的 `.spec` 文件内容替换为以下内容：

RPM spec files

```
Buildroot: /home/yyt/Downloads/deb/typora-1.9.3
Name: typora
Version: 1.9.3
Release: 2
Summary: A minimal Markdown reading & writing app.
License: Commercial (see /usr/share/doc/typora/copyright)
Distribution: Debian (Converted)
Group: Converted/editors

%define _rpmdir ../
%define _rpmfilename %%{NAME}-%%{VERSION}-%%{RELEASE}.%%{ARCH}.rpm
%define _unpackaged_files_terminate_build 0

%description
Markdown Editor converted from a deb package by alien.

%files
# 1. 执行文件
"/usr/bin/typora"

# 2. 桌面入口文件
"/usr/share/applications/typora.desktop"

# 3. 文档目录 (仅声明 typora 子目录)
%dir "/usr/share/doc/typora/"
"/usr/share/doc/typora/copyright"

# 4. 图标文件 (直接指向具体文件，不声明公共目录)
"/usr/share/icons/hicolor/128x128/apps/typora.png"
"/usr/share/icons/hicolor/256x256/apps/typora.png"
"/usr/share/icons/hicolor/32x32/apps/typora.png"
"/usr/share/icons/hicolor/64x64/apps/typora.png"

# 5. Lintian 覆盖文件
%dir "/usr/share/lintian/"
%dir "/usr/share/lintian/overrides/"
"/usr/share/lintian/overrides/typora"

# 6. Typora 核心程序目录 (递归包含所有内容)
"/usr/share/typora/"
```

------

如何重新构建并安装

请在终端中按照以下步骤操作：

1. **保存文件**：确保上面的内容已保存为 `typora-1.9.3-2.spec`。

2. **清理旧的构建环境**（可选但推荐）：

   Bash

   ```
   # 确保 Buildroot 路径正确
   mkdir -p /home/yyt/Downloads/deb/typora-1.9.3
   ```

3. 运行 rpmbuild：

   在包含 .spec 文件的目录下运行：

   Bash

   ```
   rpmbuild -bb typora-1.9.3-2.spec --buildroot /home/yyt/Downloads/deb/typora-1.9.3
   ```

4. **安装新生成的 RPM**：

   Bash

   ```
   sudo dnf install ../typora-1.9.3-2.x86_64.rpm
   ```

------

关键修改说明：

- **删除了系统公共目录**：去掉了 `%dir "/"`、`%dir "/usr/"`、`%dir "/usr/bin/"` 等。现在这个 RPM 只会向这些目录“放入”文件，而不会声明它是这些目录的“主人”。
- **简化了目录包含**：对于 `/usr/share/typora/` 及其下的数百个语言包和资源文件，不再一一列出，直接使用一条路径。RPM 会自动递归包含该文件夹下的所有内容。
- **修正了图标路径**：保留了具体图片文件的路径，去掉了对系统图标公共路径的所有权声明。

**安装完成后，你可以直接在应用菜单搜索 "Typora" 或在终端输入 `typora` 启动。如果启动报错提示缺少依赖，请告诉我报错内容。**


   ```
   ❯ sudo dnf install ./typora-1.9.3-2.x86_64.rpm
   [sudo] password for yyt: 
   Updating and loading repositories:
   Repositories loaded.
   Package                                              Arch         Version                                               Repository                        Size
   Installing:
    typora                                              x86_64       1.9.3-2                                               @commandline                 329.5 MiB
   
   Transaction Summary:
    Installing:         1 package
   
   Total size of inbound packages is 96 MiB. Need to download 0 B.
   After this operation, 329 MiB extra will be used (install 329 MiB, remove 0 B).
   Is this ok [y/N]: y
   Running transaction
   [1/3] Verify package files                                                                                            100% |   4.0   B/s |   1.0   B |  00m00s
   [2/3] Prepare transaction                                                                                             100% |   4.0   B/s |   1.0   B |  00m00s
   [3/3] Installing typora-0:1.9.3-2.x86_64                                                                              100% | 230.3 MiB/s | 329.6 MiB |  00m01s
   Warning: skipped OpenPGP checks for 1 package from repository: @commandline
   Complete!
   
   ```

###    锁定版本

------

#### 1. 软件安装到哪里了？

你可以通过 `rpm` 命令查询这个包在系统中创建的所有文件和路径：

#### 查询完整文件列表

Bash

```
rpm -ql typora
```

#### 关键路径说明

根据我们之前修改的 `.spec` 文件，它主要分布在以下地方：

- **二进制执行文件**: `/usr/bin/typora` (这是你运行命令时调用的文件)
- **核心资源文件**: `/usr/share/typora/` (包含 Electron 内核和 Typora 的代码、图标等)
- **菜单快捷方式**: `/usr/share/applications/typora.desktop` (让它出现在应用启动器里)
- **图标**: `/usr/share/icons/hicolor/...`

------

#### 2. 如何锁定版本号？

在 Fedora 中，如果你想防止某个软件被 `dnf update` 意外升级或替换，可以使用 `versionlock` 插件。这对于你自己转换的特殊 RPM 包非常有用。

#### 第一步：安装版本锁定插件

Bash

```
sudo dnf install python3-dnf-plugin-versionlock
```

#### 第二步：锁定 Typora 版本

执行以下命令，将当前的 Typora 锁定：

Bash

```
sudo dnf versionlock add typora
```

#### 第三步：验证锁定是否生效

你可以查看当前的锁定列表：

Bash

```
sudo dnf versionlock list
```

> **提示：** 只要它在列表里，以后你执行 `sudo dnf upgrade` 时，系统都会跳过对 Typora 的检查和更新。

#### (补充) 如果以后想解除锁定：

Bash

```
sudo dnf versionlock delete typora
```

------

#### 💡 验证运行

现在你可以直接输入以下命令启动它，看看是否正常：

Bash

```
typora
```

如果启动成功，说明一切完美。如果启动时终端报错（常见的是关于 **Sandbox** 的错误），你可以尝试：

Bash

```
typora --no-sandbox
```

如果带参数才能跑，我们可以通过修改 `/usr/share/applications/typora.desktop` 文件，把这个参数永久加上去，省得每次手动输。

## 破解Typora和安装插件Typora

## 仅限个人学习和研究,不涉及传播软件的,如有侵权,请联系邮箱,我会尽快处理.

破解如Ubuntu破解一样:https://blog.csdn.net/weixin_65657501/article/details/142788747

插件推荐: https://github.com/obgnail/typora_plugin

```

git clone https://github.com/hazukieq/Yporaject.git
 
sudo apt  install cargo
 
cd Yporaject/
 
cargo build


然后就是
ls target/debug
##看看结果有没有 node_inject
cargo run
sudo cp target/debug/node_inject /usr/share/typora

另外开shell

cd /usr/share/typora/
sudo chmod 777 node_inject
sudo ./node_inject 
##下方将打印就对啦
extracting node_modules.asar
adding hook.js
applying patch
packing node_modules.asar
done!
##

返回之前的终端：

cd license-gen/
cargo build
cargo  run
```

插件安装就是  		`window.html` 所在的文件夹 

```
sudo cp -r plugin /usr/share/typora/resources/  
```



```
❯ la /usr/share/typora/resources
total 20M
drwxrwxr-x. 1 root root  342 Jan  7 00:19 .
drwxrwxr-x. 1 root root  662 Jan  7 00:11 ..
-rw-rw-r--. 1 root root 185K Jun 21  2024 app.asar
drwxrwxr-x. 1 root root   18 Jan  7 00:02 app.asar.unpacked
drwxrwxr-x. 1 root root   56 Jan  7 00:02 appsrc
drwxrwxr-x. 1 root root  154 Jan  7 00:02 assets
-rw-rw-r--. 1 root root 1.2K Jun 21  2024 conf.default.json
drwxrwxr-x. 1 root root  774 Jan  7 00:02 Docs
drwxrwxr-x. 1 root root   48 Jan  7 00:02 html
-rw-rw-r--. 1 root root  10M Jun 21  2024 lib.asar
drwxrwxr-x. 1 root root  864 Jan  7 00:02 locales
drwxr-xr-x. 1 root root   62 Jan  7 00:02 node_modules
-rw-rw-r--. 1 root root 8.9M Jan  7 00:11 node_modules.asar
-rw-rw-r--. 1 root root  269 Jun 21  2024 package.json
drwxrwxr-x. 1 root root  360 Jan  7 00:02 page-dist
drwxrwxrwx. 1 root root 1.1K Jan  7 00:18 plugin
drwxrwxr-x. 1 root root  544 Jan  7 00:02 style
drwxrwxr-x. 1 root root   24 Jan  7 00:02 updater
-rw-rw-r--. 1 root root  90K Jan  7 00:19 window.html
-rw-r--r--. 1 root root  90K Jan  7 00:19 window.html.bak


```

`/usr/share/typora/resources/plugin/bin`

```
❯ sudo sh ./install_linux.sh

   ______                        ___  __          _
  /_  __/_ _____  ___  _______ _/ _ \/ /_ _____ _(_)__
   / / / // / _ \/ _ \/ __/ _ `/ ___/ / // / _ `/ / _ \
  /_/  \_, / .__/\___/_/  \_,_/_/  /_/\_,_/\_, /_/_//_/
      /___/_/                             /___/

[1/9] Checking for necessary commands
[2/9] Checking for root privileges
[3/9] Verifying plugin directory existence
[4/9] Verifying window.html existence
[5/9] Determining frame script path
[6/9] Checking window.html content for existing plugin script
[7/9] Backing up window.html
[8/9] Adjusting permissions for plugin files
[9/9] Updating window.html to inject plugin script
 
Plugin installed successfully! Please restart Typora. 
```

 主题安装位置在

```
/home/yyt/.config/Typora/themes
```

