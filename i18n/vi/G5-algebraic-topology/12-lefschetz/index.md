---
title: "Định lý điểm bất động Lefschetz"
source: content/G5-algebraic-topology/12-lefschetz/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Một ánh xạ từ một không gian vào chính nó có thể dời mọi điểm, hoặc có thể giữ cố định một vài điểm. Chương này đọc câu trả lời từ đồng điều. Ánh xạ $z \mapsto z^3$ của đường tròn giữ cố định hai điểm $1$ và $-1$. Vẽ trên hình vuông của các góc, đồ thị của nó cắt đường chéo hai lần (@fig:lef-opening), và số $2$ là độ lớn của tổng vết $1 - 3$ trên đồng điều.

::: figure fig:lef-opening {fig=g5-lef-opening width=0.55}
Ánh xạ $z \mapsto z^3$ của đường tròn, vẽ theo các góc: điểm $e^{2 \pi i t}$ đi tới $e^{2 \pi i \cdot 3t}$, nên đồ thị là $3 t$ modulo $1$ với $0 \le t < 1$. Nó cắt đường chéo tại $t = 0$ và $t = \frac{1}{2}$. Hai góc $(0, 0)$ và $(1, 1)$ là cùng một điểm của mặt xuyến các cặp.
:::

Mục 12.1 đếm bằng tay các điểm bất động của một số ánh xạ. Mục 12.2 định nghĩa số Lefschetz $L(f)$ bằng các vết trên đồng điều hữu tỉ, và chứng minh rằng các ô tính được nó. Mục 12.3 thay một ánh xạ giữa các phức đơn hình bằng một ánh xạ đơn hình. Mục 12.4 chứng minh định lý: nếu $L(f) \neq 0$ thì $f$ có một điểm bất động. Mục 12.5 đếm các điểm bất động của các ánh xạ tuyến tính của một mặt xuyến, và Mục 12.6 biến định lý thành các phát biểu về đặc trưng Euler. Mục 12.7 đếm các điểm tuần hoàn.

## Mục tiêu

Sau chương này, bạn có thể:

- tính số Lefschetz của một ánh xạ từ tác động của nó trên đồng điều, hoặc từ một ánh xạ xích tế bào, bằng tay và bằng gói Go `lefschetz`;
- chứng minh công thức vết Hopf và định lý xấp xỉ đơn hình;
- chứng minh định lý điểm bất động Lefschetz, và suy ra từ đó định lý Brouwer và tính chất điểm bất động của $\mathbb{R}P^{2n}$ và $\mathbb{C}P^{2n}$;
- đếm các điểm bất động của một ánh xạ tuyến tính của mặt xuyến $T^n$ bằng $|\det(I - A)|$;
- chứng minh rằng một dòng trên một không gian có $\chi \neq 0$ có một điểm bất động, và chặn các tác động tự do của các nhóm hữu hạn trên các mặt cầu.

## Kiến thức cần có

Từ Chương 8 bạn cần bậc và bậc địa phương (@def:cell-degree, @thm:cell-degree-properties, @lem:cell-local-sum), ánh xạ xuyên tâm (@prop:cell-antipodal), các ánh xạ tế bào và các ánh xạ xích của chúng (@def:cell-cellular-map), và đặc trưng Euler (@thm:cell-euler-invariance, @prop:cell-covering-euler). Từ Chương 10 bạn cần các vành của $\mathbb{C}P^n$ và $T^n$ (@thm:cup-projective, @prop:cup-tn), và từ Chương 9 là định lý hệ số phổ dụng (@thm:coh-uct-homology). Từ Chương 7 bạn cần phép chia trọng tâm (@def:exc-subdivision, @lem:exc-diameter), và từ Chương 6 là các phức đơn hình (@def:shom-simplicial-complex). Từ A1 bạn cần vết (@def:trace), từ A3 là dạng chuẩn Smith (@thm:fab-smith), và từ N3 là số Lebesgue (@thm:cpt-lebesgue-number).
