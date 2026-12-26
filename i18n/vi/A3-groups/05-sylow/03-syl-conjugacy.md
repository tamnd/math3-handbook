---
title: Tính liên hợp và số nhóm con Sylow
source: content/A3-groups/05-sylow/03-syl-conjugacy.md
source_hash: "d81712d2"
translator: agent
reviewed_by: ""
---

Nếu $P$ là một $p$-nhóm con Sylow của $G$ thì mỗi nhóm con liên hợp $gPg^{-1}$ cũng vậy, vì phép liên hợp bởi $g$ là một tự đẳng cấu của $G$ và giữ nguyên cấp. Định lý thứ hai nói rằng không có nhóm nào khác: các $p$-nhóm con Sylow tạo thành một lớp đối với phép liên hợp. Định lý thứ ba đếm chúng. Cả hai chứng minh đều cho một $p$-nhóm tác động và đếm các điểm bất động của nó modulo $p$, theo @prop:act-fixed-points-mod-p.

## Định lý thứ hai

::: theorem thm:syl-second (Định lý Sylow thứ hai)
Cho $G$ là một nhóm hữu hạn, $P$ là một $p$-nhóm con Sylow của $G$ và $Q$ là một $p$-nhóm con của $G$. Khi đó $Q \subseteq gPg^{-1}$ với một $g \in G$ nào đó. Nói riêng, hai $p$-nhóm con Sylow bất kỳ của $G$ đều liên hợp với nhau.
:::

::: proof
Gọi $X = G/P$ là tập các lớp kề trái của $P$. Nó có $[G : P] = m$ phần tử, và $p \nmid m$. Cho $Q$ tác động lên $X$ bằng phép nhân bên trái, $q \cdot gP = qgP$. Vì $Q$ là một $p$-nhóm, @prop:act-fixed-points-mod-p cho $|X^Q| \equiv m \not\equiv 0 \pmod p$. Vậy có một lớp kề $gP$ được mọi $q \in Q$ giữ cố định.

Ta có $qgP = gP$ nghĩa là $g^{-1} q g \in P$, tức là $q \in gPg^{-1}$. Vậy $Q \subseteq gPg^{-1}$. Nếu $Q$ cũng là một $p$-nhóm con Sylow thì $Q$ và $gPg^{-1}$ đều có $p^k$ phần tử, nên $Q = gPg^{-1}$.
:::

::: lean thm:syl-second
:::

Định lý này còn có một cách đọc thứ hai. Mọi $p$-nhóm con đều nằm trong một $p$-nhóm con Sylow, nên các $p$-nhóm con Sylow là các $p$-nhóm con lớn nhất. Chẳng hạn, mỗi nhóm con cấp 2 hoặc 4 của $S_4$ nằm trong một trong ba bản sao của $D_4$ ở @fig:syl-s4-two-subgroups.

::: figure fig:syl-s4-two-subgroups {fig=a3-syl-s4-two-subgroups width=0.9}
Ba 2-nhóm con Sylow của $S_4$. Mỗi nhóm là nhóm đối xứng của một hình vuông có các đỉnh mang nhãn từ 1 tới 4 theo một thứ tự nào đó quanh hình vuông, và mỗi nhóm giữ nguyên cặp đường chéo của hình vuông của nó. Có ba cách chia $\{1, 2, 3, 4\}$ thành hai cặp, nên có ba hình vuông.
:::

Ba nhóm con trong hình liên hợp với nhau. Hoán vị $(3\ 4)$ đánh nhãn lại hình vuông thứ nhất thành hình vuông thứ hai, nên nó liên hợp nhóm con thứ nhất thành nhóm con thứ hai. Tương tự, $(2\ 3)$ liên hợp nhóm con thứ nhất thành nhóm con thứ ba.

## Định lý thứ ba

Viết $N_G(P) = \{g \in G : gPg^{-1} = P\}$ cho chuẩn hóa tử của $P$, như trong @def:act-centralizer. Nó là một nhóm con chứa $P$.

::: theorem thm:syl-third (Định lý Sylow thứ ba)
Cho $G$ là một nhóm hữu hạn với $|G| = p^k m$ và $p \nmid m$, và cho $P$ là một $p$-nhóm con Sylow. Khi đó:

1. $n_p = [G : N_G(P)]$;
2. $n_p$ chia hết $m$;
3. $n_p \equiv 1 \pmod p$.
:::

::: proof
Cho $G$ tác động lên $\operatorname{Syl}_p(G)$ bằng phép liên hợp, $g \cdot Q = gQg^{-1}$. Theo @thm:syl-second, tác động này có một quỹ đạo, gồm các nhóm con liên hợp của $P$. Nhóm con ổn định của $P$ là $N_G(P)$, nên theo @prop:act-class-size quỹ đạo có $[G : N_G(P)]$ phần tử. Điều này chứng minh phần 1.

Với phần 2, $P \subseteq N_G(P) \subseteq G$, nên quy tắc tháp (@prop:cos-index-tower) cho $m = [G : P] = [G : N_G(P)] \, [N_G(P) : P] = n_p \, [N_G(P) : P]$. Vậy $n_p$ chia hết $m$.

Với phần 3, cho nhóm con $P$ tác động lên $\operatorname{Syl}_p(G)$ bằng phép liên hợp. Theo @prop:act-fixed-points-mod-p, $n_p$ đồng dư modulo $p$ với số điểm bất động. Nhóm con $P$ là một điểm bất động. Gọi $Q$ là một điểm bất động bất kỳ, nên $xQx^{-1} = Q$ với mọi $x \in P$, tức là $P \subseteq N_G(Q)$. Khi đó $P$ và $Q$ là các nhóm con của $N_G(Q)$ có cấp $p^k$. Vì $|N_G(Q)|$ chia hết $|G|$, chúng là các $p$-nhóm con Sylow của $N_G(Q)$. Theo @thm:syl-second, áp dụng trong nhóm $N_G(Q)$, có $y \in N_G(Q)$ với $P = yQy^{-1}$. Nhưng $yQy^{-1} = Q$ theo định nghĩa của $N_G(Q)$. Vậy $P = Q$, có đúng một điểm bất động, và $n_p \equiv 1 \pmod p$.
:::

::: lean thm:syl-third
:::

::: corollary cor:syl-normal-iff-unique (Một nhóm con Sylow chuẩn tắc)
Cho $P$ là một $p$-nhóm con Sylow của $G$. Khi đó $n_p = 1$ khi và chỉ khi $P$ chuẩn tắc trong $G$.
:::

::: proof
Theo @thm:syl-second, các $p$-nhóm con Sylow là các nhóm con liên hợp $gPg^{-1}$. Vậy $n_p = 1$ khi và chỉ khi $gPg^{-1} = P$ với mọi $g$, và đó chính là định nghĩa của một nhóm con chuẩn tắc.
:::

::: lean cor:syl-normal-iff-unique
:::

::: example ex:syl-counts (Các số đếm trong S4 và A5)
1. Trong $S_4$, có cấp $24 = 8 \cdot 3$, định lý cho phép $n_2 \in \{1, 3\}$ và $n_3 \in \{1, 4\}$. Một bản sao của $D_4$ không chuẩn tắc: $(3\ 4)$ liên hợp nó thành một bản sao khác. Vậy $n_2 = 3$, và $N_{S_4}(D_4) = D_4$, có chỉ số 3. Bốn nhóm con cấp 3 cho $n_3 = 4$, và chuẩn hóa tử của $\langle (1\ 2\ 3) \rangle$ là bản sao của $S_3$ giữ cố định 4, có chỉ số 4.
2. Trong $A_5$, có cấp $60 = 4 \cdot 3 \cdot 5$, định lý cho phép $n_5 \in \{1, 6\}$, $n_3 \in \{1, 4, 10\}$ và $n_2 \in \{1, 3, 5, 15\}$. 24 phần tử cấp 5 nằm trong các nhóm con cấp 5, mỗi nhóm chứa 4 phần tử như vậy, và hai nhóm con như vậy chỉ giao nhau tại $e$. Vậy $n_5 = 24/4 = 6$. Tương tự, 20 phần tử cấp 3 cho $n_3 = 20/2 = 10$. Cuối cùng, gọi $V$ là bản sao của $V_4$ giữ cố định 5. Một phần tử $g$ chuẩn hóa $V$ thì liên hợp các phần tử của nó thành các phần tử giữ cố định $g(5)$, nên $g(5) = 5$. Do đó $N_{A_5}(V)$ là nhóm gồm 12 hoán vị chẵn giữ cố định 5, và $n_2 = 60/12 = 5$.
:::

## Các số đếm được phép

Trước khi bạn tìm các nhóm con Sylow, định lý thứ ba cho bạn biết điều gì sẽ xảy ra. Viết $|G| = p^k m$ với $p \nmid m$. Khi đó $n_p$ là một ước $d$ của $m$ với $d \equiv 1 \pmod p$. Một chương trình ngắn liệt kê các ước này.

::: algorithm alg:syl-admissible (Các số nhóm con Sylow được phép)
Đầu vào: một cấp $n$ và một số nguyên tố $p$. Đầu ra: các số $n_p$ mà @thm:syl-third cho phép đối với một nhóm cấp $n$.

1. Chia $n$ cho $p$ chừng nào thương còn là số nguyên, để được $n = p^k m$ với $p \nmid m$.
2. Với $d = 1, 2, \dots, m$, giữ lại $d$ khi $d$ chia hết $m$ và $d \equiv 1 \pmod p$.
3. Trả về danh sách các $d$ được giữ lại.
:::

```go file=examples/A3/sylow/sylow.go region=admissible
_, m := Split(n, p)
var ds []int
for d := 1; d <= m; d++ {
    if m%d == 0 && d%p == 1%p {
        ds = append(ds, d)
    }
}
return ds
```

Với $n = 60$, hàm trả về $\{1, 3, 5, 15\}$ cho $p = 2$, $\{1, 4, 10\}$ cho $p = 3$ và $\{1, 6\}$ cho $p = 5$, như trong @ex:syl-counts. Gói này cũng có một hàm `Subgroups` tìm các nhóm con Sylow của một nhóm nhỏ từ bảng Cayley của nó. Hàm bắt đầu từ $\{e\}$ và mỗi lần thêm một phần tử có cấp là một lũy thừa của $p$, với phép lấy bao đóng của Chương 2. Các phép thử kiểm tra các số đếm cho $S_3$, $S_4$, $A_4$, $A_5$, $D_5$ và $\mathbb{Z}/12$, và các số đếm của @sec:syl-matrix cho $\mathrm{GL}_3(\mathbb{F}_2)$.

::: check chk:syl-conjugacy
1. Một nhóm cấp 21 có đúng một nhóm con cấp 7. Vì sao nhóm con này chuẩn tắc?
2. Liệt kê các giá trị của $n_2$ và $n_3$ mà @thm:syl-third cho phép đối với một nhóm cấp 48.
3. Một nhóm cấp 24 có $n_3 = 4$. Chuẩn hóa tử của một 3-nhóm con Sylow có cấp bao nhiêu?
4. Vì sao hai nhóm con cấp 5 khác nhau của một nhóm không giao nhau ngoài $e$?
:::
