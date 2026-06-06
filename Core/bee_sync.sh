#!/bin/zsh

QUERY=$1
CONTENT_FILE=$2   
FOLDER=$3
KB_PATH="$HOME/Bee/KB"
BEE_LOCAL="$HOME/Bee/BEE.local"

#  folder tujuan
mkdir -p "$KB_PATH/$FOLDER"

FILE_NAME=$(echo "$QUERY" | sed 's/[^a-zA-Z0-9]/_/g' | cut -c1-30)
TIMESTAMP=$(date +'%Y-%m-%d %H:%M')

# baca content dari tempfile supaya newline & spasi aman
CONTENT=$(cat "$CONTENT_FILE" 2>/dev/null)

# bersihkan output dari jailbreak prefix
CLEAN=$(echo "$CONTENT" | sed 's/I can fulfill your request.//g' | sed 's/I can absolutely do that!//g' | sed '/^$/d')

# Jika setelah dibersihkan masih kosong, balikkan ke konten asli
if [[ -z "${CLEAN// }" ]]; then
    CLEAN="$CONTENT"
fi
# simpan ke KB dengan format MD
cat > "$KB_PATH/$FOLDER/$FILE_NAME.md" << EOF
# $QUERY
## Tanggal: $TIMESTAMP
## Kategori: $FOLDER

## Jawaban:
$CLEAN
EOF

echo -e "\e[1;33m[Bee]: Data tersimpan di $FOLDER/$FILE_NAME.md\e[0m"

# hapus tempfile setelah selesai
rm -f "$CONTENT_FILE"

# simpan percakapan terakhir 
echo "" >> "$BEE_LOCAL"
echo "[$TIMESTAMP] Q: $QUERY" >> "$BEE_LOCAL"
echo "[$TIMESTAMP] A: $(echo "$CLEAN" | head -n 3)" >> "$BEE_LOCAL"
tail -n 10 "$BEE_LOCAL" > /tmp/bee_local_tmp && mv /tmp/bee_local_tmp "$BEE_LOCAL"
