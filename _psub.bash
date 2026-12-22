#!/bin/bash
# vim:set ts=4 sw=4 tw=80 et ai si cindent cino=L0,b1,(1s,U1,m1,j1,J1,)50,*90 cinkeys=0{,0},0),0],\:,!^F,o,O,e,0=break:

dir="$(dirname "${0}")"
cd "${dir}"

. ./ENV/bin/activate
exec python3 -c "import pSub; pSub.cli()" "${@}"

