---
title: "Định lý không gian con Schmidt"
source: content/T8-diophantine-approximation/09-subspace-theorem/index.md
source_hash: "42cf60c6"
translator: agent
reviewed_by: ""
---

Định lý Roth cho một cận của tích hai dạng tuyến tính tại các điểm nguyên. Định lý không gian con Schmidt cho một cận của tích $n$ dạng với $n$ biến: các điểm mà tại đó tích nhỏ hơn $\lvert x\rvert^{-\delta}$ nằm trong hữu hạn không gian con thực sự. Từ đó ta được các số mũ tốt nhất của phép xấp xỉ đồng thời các số đại số, và tính hữu hạn nghiệm của các phương trình dạng norm. Nó cũng cho tính siêu việt của các số vô tỉ có những khối chữ số dài lặp lại. @fig:dsub-planes cho thấy một ví dụ: gần như mọi giá trị nhỏ nằm trong ba mặt phẳng.

::: figure fig:dsub-planes {fig=t8-dsub-planes width=0.85}
Các điểm nguyên $u = (x, y, z)$, gồm $24$ điểm, với $\lvert u\rvert = \max(\lvert x\rvert, \lvert y\rvert, \lvert z\rvert) \leq 60$ và $\lvert u\rvert\,\lvert L_1L_2L_3(u)\rvert < 1$ cho ba dạng $x + \sqrt2\,y + \sqrt3\,z$, $x + \sqrt2\,y - \sqrt3\,z$ và $x - \sqrt2\,y - \sqrt3\,z$. Hai mươi điểm trong số đó nằm trong các mặt phẳng $x = 0$, $y = 0$ và $z = 0$, vẽ màu xám. Bốn điểm còn lại nằm trên hai đường thẳng, vẽ nét đứt.
:::

Ta chứng minh định lý với $n = 3$ bằng một vật lồi thay đổi theo một tham số $Q$, đa thức của Roth theo các khối biến, và bổ đề Roth cho các siêu phẳng. Với $n \geq 4$ và với hữu hạn chỗ, ta phát biểu nó mà không chứng minh.

## Mục tiêu

Sau chương này, bạn có thể:

- đưa định lý về dạng tham số của nó, và tính các cực tiểu của các vật lồi;
- tính độ cao của một siêu phẳng hữu tỉ;
- theo dõi chứng minh với $n = 3$ với các lựa chọn theo đúng thứ tự;
- dùng định lý cho phép xấp xỉ, các dạng norm và các chữ số.

## Kiến thức cần có

Từ Chương 1, bạn cần các cực tiểu liên tiếp (@def:dgeo-successive-minima), định lý Minkowski thứ hai (@thm:dgeo-second-theorem) và các vật đối cực (@prop:dgeo-polar). Từ Chương 5, bạn cần bổ đề Siegel trong một trường số (@cor:dgsc-siegel-number-field) và bất đẳng thức Liouville (@lem:dgsc-liouville). Từ Chương 7, bạn cần dàn các nghiệm của một hệ (@prop:dsie-kernel-lattice), và từ Chương 8 là định lý Roth (@thm:drot-roth) và bổ đề Roth (@thm:drot-roth-lemma).
