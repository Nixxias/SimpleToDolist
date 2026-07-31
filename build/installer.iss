#define MyAppName      "Focus To-Do"
#define MyAppPublisher "Natalia Szczepanik"
#define MyAppExeName   "FocusToDo.exe"
#define MyAppId        "{{B7E2A1F4-C3D8-4E9B-A012-5F678901BCDE}"

; Wersja jest przekazywana z build.bat jako parametr /DMyAppVersion=x.y.z
#ifndef MyAppVersion
  #define MyAppVersion "1.0.0"
#endif

[Setup]
AppId={#MyAppId}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}
AllowNoIcons=yes
OutputDir=..\dist
OutputBaseFilename=FocusToDo_Setup_{#MyAppVersion}
SetupIconFile=..\icon\logo.ico
UninstallDisplayIcon={app}\{#MyAppExeName}
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
CloseApplications=yes
RestartApplications=no
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "polish";  MessagesFile: "compiler:Languages\Polish.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Utwórz skrót na pulpicie"; \
  GroupDescription: "{cm:AdditionalIcons}"; Flags: checked
Name: "autostart";   Description: "Uruchamiaj automatycznie przy starcie Windows"; \
  GroupDescription: "Uruchamianie:"; Flags: unchecked

[Files]
Source: "..\dist\FocusToDo\{#MyAppExeName}"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\dist\FocusToDo\_internal\*"; DestDir: "{app}\_internal"; \
  Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\{#MyAppName}";              Filename: "{app}\{#MyAppExeName}"
Name: "{group}\Odinstaluj {#MyAppName}";   Filename: "{uninstallexe}"
Name: "{commondesktop}\{#MyAppName}";      Filename: "{app}\{#MyAppExeName}"; \
  Tasks: desktopicon; IconFilename: "{app}\_internal\icon\logo.ico"

[Registry]
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; \
  ValueType: string; ValueName: "{#MyAppName}"; \
  ValueData: """{app}\{#MyAppExeName}"""; \
  Flags: uninsdeletevalue; Tasks: autostart

[Run]
Filename: "{app}\{#MyAppExeName}"; \
  Description: "Uruchom {#MyAppName}"; \
  Flags: nowait postinstall skipifsilent

[UninstallDelete]
; Usuwa dane aplikacji po odinstalowaniu (opcjonalnie - zapytaj usera)
; Type: filesandordirs; Name: "{localappdata}\FocusToDo"
