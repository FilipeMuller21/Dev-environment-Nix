{ pkgs ? import <nixpkgs> { config = { allowUnfree = true; }; } }:

pkgs.mkShell {
  buildInputs = with pkgs; [
    jdk21
    maven
    gradle
    jetbrains.idea # Or idea-ultimate
  ];

  # Set JAVA_HOME automatically when entering the shell
  shellHook = ''
    export JAVA_HOME=${pkgs.jdk21.home}
  '';
}

