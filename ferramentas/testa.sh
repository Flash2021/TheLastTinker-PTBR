# teste do instalador em CÓPIA (teste_inst/jogo), nunca no jogo real
cd "$(dirname "$0")/.."
DD="the last tinker_Data"; T=teste_inst/jogo; D="$(cygpath -w "$PWD/$T")"
ARQS="level0 level44 resources.assets sharedassets0.assets sharedassets1.assets sharedassets3.assets sharedassets22.assets sharedassets42.assets"
prep(){ rm -rf teste_inst; mkdir -p "$T/$DD"; printf MZ > "$T/the last tinker.exe"; for a in $ARQS; do cp backup/$a "$T/$DD/"; done; }
est(){ o=0; p=0; x=0; for a in $ARQS; do if cmp -s "$T/$DD/$a" backup/$a; then o=$((o+1)); elif cmp -s "$T/$DD/$a" saida/$a; then p=$((p+1)); else x=$((x+1)); fi; done
       echo "orig=$o PT=$p outro=$x | volta: $(find $T/PTBR_Traducao/volta -type f 2>/dev/null | wc -l) | sobras: $(find "$T/$DD" -name '*.ptbr' -o -name '*.antigo' | wc -l)"; }
ins(){ MSYS_NO_PATHCONV=1 instalador/saida/teste.exe /VERYSILENT /SUPPRESSMSGBOXES /NORESTART "/DIR=$D" "/LOG=$(cygpath -w $PWD/teste_inst/log_$2.txt)"; echo -n "$1 codigo $? -> "; est; }
des(){ MSYS_NO_PATHCONV=1 $T/PTBR_Traducao/unins000.exe /VERYSILENT /SUPPRESSMSGBOXES /NORESTART; c=$?; sleep 8; echo -n "$1 codigo $c -> "; est; }
prep; echo -n "inicio "; est
ins instala 1; ins reinstala 2; des desinstala
A1="$D\\the last tinker_Data\\level44"
powershell -NoProfile -Command "\$f=[IO.File]::Open('$A1','Open','Read','None'); Start-Sleep 25; \$f.Close()" & sleep 2; ins "jogo aberto" 3; wait; echo -n "depois do jogo fechar: "; est
printf x >> "$T/$DD/level0"; ins "versao diferente" 4; cp backup/level0 "$T/$DD/"
ins "instala de novo" 5; cp backup/sharedassets1.assets "$T/$DD/"; ins "Steam restaurou um arquivo" 6
printf x >> "$T/$DD/level44"; des "desinstala com level44 atualizado pela Steam"; c1=$(cmp -s "$T/$DD/level44" backup/level44 && echo igual || echo diferente); echo "  (level44 atualizado ficou: $c1 ao original — esperado: diferente, nao mexe)"; cp backup/level44 "$T/$DD/"
echo -n "final "; est; find $T -type f | grep -v "$DD/\|tinker.exe"
