# Hilfsfunktion: legt eine lokale Kopie eines (Drive-)PDFs im Cache an und gibt den Pfad aus.
# Google Drive (rclone) ist beim direkten Lesen sehr langsam, daher immer über diese Kopie arbeiten.
lokal() {
  local src="$1" c="$HOME/.cache/skript-zusammenfassung"; mkdir -p "$c"
  local dst="$c/$(basename "$src")"
  if [ ! -f "$dst" ] || [ "$(stat -c %s "$src")" != "$(stat -c %s "$dst")" ]; then timeout 300 cp "$src" "$dst"; fi
  echo "$dst"
}
