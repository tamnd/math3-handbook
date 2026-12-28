---
title: "Bài tập"
source: content/A15-finite-group-theory/08-projective-special-linear/exercises.md
source_hash: "47805cda"
translator: agent
reviewed_by: ""
---

::: exercise exr:pslq-psl33 {level=1}
Tính cấp của $\mathrm{PSL}_3(3)$. Chứng minh rằng nhóm này không đẳng cấu với một nhóm thay phiên nào, và cũng không đẳng cấu với một nhóm $\mathrm{PSL}_2(q)$ nào.
:::

::: exercise exr:pslq-center-sl45 {level=1}
Tìm tâm của $\mathrm{SL}_4(5)$. Nó đẳng cấu với nhóm nào? So sánh cấp của $\mathrm{SL}_4(5)$ và cấp của $\mathrm{PSL}_4(5)$.
:::

::: exercise exr:pslq-transvection-inverse {level=1}
Cho $t_{a,f}$ là một phép co dịch của $\mathbb{F}_q^n$, và cho $q$ là một lũy thừa của $p$.

1. Chứng minh rằng nghịch đảo của $t_{a,f}$ là $t_{a,-f}$, và rằng $t_{a,f}$ có cấp $p$.
2. Khi nào thì $t_{a,f} = t_{b,g}$?
:::

::: exercise exr:pslq-lines {level=1}
Một đường thẳng của $\mathbb{F}_q^3$ là một tập $v + L$ với một không gian con $L$ có số chiều 1. Có bao nhiêu đường thẳng đi qua 0? Có tất cả bao nhiêu đường thẳng? Cho biết các con số với $q = 2$ và $q = 3$.
:::

::: exercise exr:pslq-sl23 {level=2}
Cho $G = \mathrm{SL}_2(3)$.

1. Chứng minh rằng $-1$ là phần tử cấp 2 duy nhất trong $G$.
2. Chứng minh rằng nghịch ảnh của nhóm con chuẩn tắc cấp 4 của $\mathrm{PSL}_2(3) \cong A_4$ là một nhóm quaternion $Q_8$.
3. Chứng minh rằng $G' = Q_8$, và rằng $G/G'$ có cấp 3.
:::

::: exercise exr:pslq-transvection-classes {level=2}
Chứng minh rằng $\mathrm{SL}_2(q)$ có $q^2 - 1$ phép co dịch. Chứng minh rằng chúng tạo thành một lớp liên hợp nếu $q$ chẵn, và hai lớp, mỗi lớp có $(q^2 - 1)/2$ phần tử, nếu $q$ lẻ.
:::

::: exercise exr:pslq-two-transitive {level=2}
Cho $n \ge 2$, và cho $X$ là tập các điểm của $\mathbb{F}_q^n$.

1. Chứng minh rằng $\mathrm{PGL}_n(q)$ là 2-bắc cầu trên $X$, và là 3-bắc cầu với $n = 2$.
2. Cho $n \ge 3$. Chứng minh rằng $\mathrm{PGL}_n(q)$ có đúng hai quỹ đạo trên các bộ ba điểm khác nhau. Điều gì phân biệt hai quỹ đạo này?
:::

::: exercise exr:pslq-two-point {level=2}
Cho $G = \mathrm{PSL}_2(q)$ và $d = \gcd(2, q - 1)$.

1. Chứng minh rằng nhóm con ổn định của hai điểm là nhóm cyclic cấp $(q - 1)/d$.
2. Chứng minh rằng $G$ có $d$ quỹ đạo trên các bộ ba điểm khác nhau của đường thẳng xạ ảnh. Với những $q$ nào thì $G$ là 3-bắc cầu?
:::

::: exercise exr:pslq-sylow-count {level=2}
Cho $q$ là một lũy thừa của $p$, và cho $U$ và $B$ là các nhóm của @def:pslq-flag.

1. Chứng minh rằng cờ chính tắc là cờ đầy đủ duy nhất được $U$ giữ cố định.
2. Chứng minh rằng $B$ là chuẩn hóa tử của $U$ trong $\mathrm{GL}_n(q)$, và tìm số $p$-nhóm con Sylow của $\mathrm{GL}_n(q)$.
:::

::: exercise exr:pslq-unipotent {level=2}
Một ma trận $g$ được gọi là lũy đơn (unipotent) nếu $g - 1$ lũy linh.

1. Chứng minh rằng $\mathrm{GL}_3(2)$ có 64 phần tử lũy đơn.
2. Chứng minh rằng một phần tử cấp 4 nằm trong đúng một 2-nhóm con Sylow, và một phần tử cấp 2 nằm trong đúng năm 2-nhóm con Sylow. Kiểm tra các con số bằng cách đếm các cặp $(g, P)$, trong đó $P$ là một 2-nhóm con Sylow và $g \in P$.
:::

::: exercise exr:pslq-a5-iwasawa {level=2}
Dùng @lem:pslq-iwasawa với nhóm con ổn định $A_4$ của một điểm và nhóm con chuẩn tắc $V_4$ của nó để chứng minh rằng $A_5$ là nhóm đơn. Điều gì hỏng nếu bạn thử làm như vậy với $A_4$ trên bốn điểm, và với $A_6$ trên sáu điểm?
:::

::: exercise exr:pslq-involutions {level=2}
Chứng minh rằng mọi phép đối hợp của $\mathrm{PSL}_2(q)$ đều liên hợp với nhau. Có bao nhiêu phép đối hợp? Đưa ra một công thức với $q$ chẵn, và với $q$ lẻ có số dư 1 và 3 modulo 4.
:::

::: exercise exr:pslq-sylow-dihedral {level=3}
Cho $q$ lẻ. Chứng minh rằng các 2-nhóm con Sylow của $\mathrm{PSL}_2(q)$ là các nhóm nhị diện có cấp ít nhất là 4, trong đó $V_4$ được coi là nhóm nhị diện cấp 4. *Gợi ý:* viết $q - \varepsilon$ với $\varepsilon = \pm 1$ cho số là bội của 4, và tìm một nhóm con nhị diện cấp $q - \varepsilon$.
:::

::: exercise exr:pslq-inverse-transpose {level=3}
Cho $\alpha$ là tự đẳng cấu của $\mathrm{PSL}_n(q)$ đến từ $g \mapsto (g^T)^{-1}$.

1. Chứng minh @eq:pslq-inverse-transpose.
2. Cho $n \ge 3$. Chứng minh rằng không có hoán vị $\tau$ nào của các điểm sao cho $\alpha(g) = \tau g\tau^{-1}$ với mọi $g$. Vậy $\alpha$ không phải là một tích của các tự đẳng cấu trong, tự đẳng cấu chéo và tự đẳng cấu trường.
:::

::: exercise exr:pslq-m10 {level=3}
Xét ba nhóm cấp 720 trong @ex:pslq-ten-points.

1. Chứng minh rằng $\mathrm{PGL}_2(9)$ có các phần tử cấp 10.
2. Chứng minh rằng $M_{10}$ không có phần tử cấp 2 nào nằm ngoài $\mathrm{PSL}_2(9)$.
3. Chứng minh rằng không có hai nhóm nào trong ba nhóm này đẳng cấu với nhau.
:::

::: exercise exr:pslq-subgroups-seven {level=3}
Tìm mọi nhóm con của nhóm đơn $G$ cấp 168, sai khác phép liên hợp, và số nhóm con trong mỗi lớp. *Gợi ý:* dùng $G = \mathrm{GL}_3(2)$. Chứng minh rằng một nhóm con có cấp không chia hết cho 7 thì giữ cố định một vectơ khác không hoặc một mặt phẳng.
:::

::: exercise exr:pslq-generating {level=4 compute=true}
Viết một chương trình tìm số $m(p)$ các cặp $(g, h)$ sinh ra $\mathrm{PSL}_2(p)$.

1. Tính $m(p)$ và tỉ lệ $\pi(p) = m(p)/|G|^2$ với mọi số nguyên tố $p \le 31$. Bạn dùng phép liên hợp như thế nào để chương trình chạy nhanh hơn?
2. Chứng minh rằng $m(p)$ chia hết cho $p(p^2 - 1)$ với mỗi số nguyên tố $p$. Dùng điều này làm một phép thử cho chương trình.
3. Hai cặp là tương đương nếu một tự đẳng cấu của nhóm biến cặp này thành cặp kia. $A_5$ có bao nhiêu lớp các cặp sinh ra nó?
:::

::: exercise exr:pslq-lean-card {level=2 lean=true}
Chứng minh trong Lean rằng $\mathrm{SL}_2(3)$ có 24 phần tử. Trong Mathlib, nhóm này là `Matrix.SpecialLinearGroup (Fin 2) (ZMod 3)`. Nó là một kiểu hữu hạn có phép so sánh bằng quyết định được, nên một thủ tục quyết định có thể đếm các phần tử.
:::

## Cùng trao đổi

- *Dạy lại.* Vẽ các điểm của mặt phẳng trên $\mathbb{F}_5$ thành một hình vuông $5 \times 5$. Nhờ ai đó dịch hàng ở độ cao $y$ sang phải $y$ bước, rồi dịch mỗi cột lên trên theo cùng cách ấy. Tích là ma trận nào? Các điểm đi tới đâu nếu bạn lặp lại việc này?
- Bổ đề Iwasawa cần ba điều kiện. Với mỗi điều kiện, hãy nêu một nhóm thỏa mãn hai điều kiện còn lại và không phải là nhóm đơn modulo hạt nhân. Các ví dụ của bạn có nhỏ không?
- Công thức cho số cờ đầy đủ vẫn có nghĩa với $q = 1$ và cho $n!$. Trong một "không gian trên trường có một phần tử", một cờ có thể là gì? Những công thức nào khác của chương này có ý nghĩa với $q = 1$?
- Dự án: Vẽ 12 điểm của đường thẳng xạ ảnh trên $\mathbb{F}_{11}$ thành các đỉnh của một khối hai mươi mặt đều, như trong @ex:pslq-eleven. $r$ và $t$ là những phép quay nào? Tìm một nhóm con $A_5$ thứ hai không liên hợp với nhóm con thứ nhất trong $\mathrm{PSL}_2(11)$.
