---
title: "Các nhóm hầu đơn"
source: content/A15-finite-group-theory/07-fitting-subgroups/07-gfit-almost-simple.md
source_hash: "5ad56555"
translator: agent
reviewed_by: ""
---

Nhóm $S_5$ nhúng vào $\operatorname{Aut}(A_5)$, vì nhóm con Fitting suy rộng của nó là $A_5$. Nhiều nhóm cũng nằm như vậy giữa một nhóm đơn và nhóm tự đẳng cấu của nó. Trong mục này, ta tìm hiểu xem ở giữa có bao nhiêu chỗ. Ví dụ hay nhất là $S_6$, nhóm có nhiều tự đẳng cấu hơn ta chờ đợi.

## Giữa một nhóm đơn và các tự đẳng cấu của nó

Cho $T$ là một nhóm và $c_t$ là phép liên hợp $x \mapsto txt^{-1}$ của $T$. Các tự đẳng cấu trong $c_t$ tạo thành nhóm $\operatorname{Inn}(T)$. Với $\alpha \in \operatorname{Aut}(T)$, ta có
$$
\alpha \, c_t \, \alpha^{-1} = c_{\alpha(t)} ,
$$ {#eq:gfit-inner-conjugate}
nên $\operatorname{Inn}(T)$ chuẩn tắc trong $\operatorname{Aut}(T)$. Thương $\operatorname{Out}(T) = \operatorname{Aut}(T)/\operatorname{Inn}(T)$ là **nhóm tự đẳng cấu ngoài** của $T$. Một tự đẳng cấu không phải là tự đẳng cấu trong được gọi là tự đẳng cấu ngoài. Nếu $Z(T) = 1$, thì $t \mapsto c_t$ là một đẳng cấu từ $T$ đến $\operatorname{Inn}(T)$.

::: definition def:gfit-almost-simple (Nhóm hầu đơn) {lean="none: không có trong Mathlib"}
Một nhóm hữu hạn $G$ là một **nhóm hầu đơn** (almost simple group) nếu có một nhóm đơn không abel $T$ sao cho $G$ đẳng cấu với một nhóm $H$ thỏa mãn $\operatorname{Inn}(T) \le H \le \operatorname{Aut}(T)$.
:::

Ta có thể quyết định điều này ngay bên trong $G$ mà không cần xét $\operatorname{Aut}(T)$.

::: proposition prop:gfit-almost-simple (Tiêu chuẩn cho các nhóm hầu đơn) {lean="none: Mathlib không có nhóm con Fitting suy rộng"}
Một nhóm hữu hạn $G$ là hầu đơn khi và chỉ khi $F^*(G)$ là một nhóm đơn không abel. Trong trường hợp này, nhóm $T$ của định nghĩa đẳng cấu với $F^*(G)$.
:::

::: proof
Cho $S = F^*(G)$ là đơn và không abel. Theo @thm:gfit-bender, tâm hóa tử $C_G(S)$ nằm trong $S$, nên nó là $Z(S) = 1$. Theo @eq:gfit-action, phép liên hợp nhúng $G$ vào $\operatorname{Aut}(S)$, và nó biến $S$ thành toàn bộ $\operatorname{Inn}(S)$. Vậy $G$ là hầu đơn với $T = S$.

Ngược lại, cho $I \le G \le \operatorname{Aut}(T)$ với $I = \operatorname{Inn}(T) \cong T$. Nếu $\alpha$ giao hoán với mọi $c_t$, thì $c_{\alpha(t)} = c_t$ theo @eq:gfit-inner-conjugate. Vì $Z(T) = 1$, điều này có nghĩa là $\alpha(t) = t$ với mọi $t$. Vậy $C_G(I) = 1$. Nhóm $I$ chuẩn tắc và đơn, nên nó là một thành phần của $G$. Các thành phần khác và $F(G)$ giao hoán với $I$ theo @thm:gfit-layer và @eq:gfit-ef. Vậy chúng là $1$, và $F^*(G) = I$.
:::

Với $n \ge 5$, các nhóm $A_n$ và $S_n$ là hầu đơn. Nhóm $A_5 \times \mathbb{Z}/2$ thì không, vì nó là nhóm con Fitting suy rộng của chính nó. Nhóm $\operatorname{Out}(T)$ lớn đến đâu? Năm 1926, Schreier phỏng đoán rằng nhóm $\operatorname{Out}(T)$ giải được với mỗi nhóm đơn hữu hạn $T$. Đây là **giả thuyết Schreier**. Nó đúng, nhưng chứng minh đã biết đi qua sự phân loại các nhóm đơn hữu hạn. Người ta lấy danh sách các nhóm này và tính $\operatorname{Out}(T)$ cho từng nhóm trong đó [@smith2018]. Ta không chứng minh nó. Khi ta dùng nó ở Mục 7.8, nó sẽ là một giả thiết.

## Lũy thừa của một nhóm đơn

Đế của một nhóm với $F(G) = 1$ là một tích của các nhóm đơn theo @cor:gfit-socle. Vì vậy ta cũng muốn biết các tự đẳng cấu của $T^k = T \times \dots \times T$. Một số tự đẳng cấu là hiển nhiên: ta có thể áp dụng một tự đẳng cấu của $T$ trong mỗi tọa độ, và ta có thể hoán vị các tọa độ.

::: theorem thm:gfit-power (Các tự đẳng cấu của một lũy thừa) {lean="none: không có trong Mathlib"}
Cho $T$ là một nhóm đơn hữu hạn không abel và $k \ge 1$. Khi đó
$$
\operatorname{Aut}(T^k) \cong \operatorname{Aut}(T) \wr S_k \quad \text{và} \quad \operatorname{Out}(T^k) \cong \operatorname{Out}(T) \wr S_k .
$$ {#eq:gfit-power}
:::

::: proof
Cho $T_i \le T^k$ là nhóm các phần tử bằng $1$ ở ngoài tọa độ $i$. Một nhóm con chuẩn tắc của $T^k$ nằm trong $T_i$ thì chuẩn tắc trong $T_i \cong T$. Vậy $T_i$ là một nhóm con chuẩn tắc tối tiểu của $T^k$.

Không có nhóm nào khác. Cho $M$ là một nhóm con chuẩn tắc tối tiểu, và cho $m \in M$ có một tọa độ $m_i \ne 1$. Vì $Z(T) = 1$, có một $t \in T_i$ không giao hoán với $m_i$. Chỉ tọa độ $i$ của $[m, t]$ khác $1$, nên $1 \ne [m, t] \in M \cap T_i$. Cả $M$ và $T_i$ đều tối tiểu, do đó $M = T_i$.

Bây giờ cho $\alpha \in \operatorname{Aut}(T^k)$. Nó hoán vị các nhóm con chuẩn tắc tối tiểu, nên $\alpha(T_i) = T_{\sigma(i)}$ với một $\sigma \in S_k$ nào đó. Cho $\pi_\sigma$ là tự đẳng cấu chuyển phần tử ở vị trí $i$ đến vị trí $\sigma(i)$, như trong @eq:sdp-shuffle. Khi đó $\pi_\sigma^{-1}\alpha$ biến mỗi $T_i$ thành chính nó. Vậy nó tác động bằng một $\alpha_i \in \operatorname{Aut}(T)$ nào đó trong tọa độ $i$. Nó nằm trong nhóm con $\operatorname{Aut}(T)^k$ của $\operatorname{Aut}(T^k)$.

Do đó $\operatorname{Aut}(T^k)$ là tích của $\operatorname{Aut}(T)^k$ và nhóm gồm mọi $\pi_\sigma$. Hai nhóm này có giao là $1$. Phép liên hợp bởi $\pi_\sigma$ di chuyển các phần tử của bộ $(\alpha_1, \dots, \alpha_k)$ theo $\sigma$. Vậy nhóm này là tích vòng hoa của @def:sdp-wreath.

Các tự đẳng cấu trong của $T^k$ tạo thành nhóm con chuẩn tắc $\operatorname{Inn}(T)^k$ của $\operatorname{Aut}(T)^k$. Ta lấy thương theo nó và được $\operatorname{Out}(T)^k$, với $S_k$ tác động lên các tọa độ.
:::

Chứng minh chỉ dùng một lần rằng $T$ không abel, dưới dạng $Z(T) = 1$. Với $T = \mathbb{Z}/2$ và $k = 2$, định lý sai: $\operatorname{Aut}(V_4)$ có cấp 6, nhưng $\operatorname{Aut}(\mathbb{Z}/2) \wr S_2$ có cấp 2.

## Các tự đẳng cấu của các nhóm đối xứng

Có phải mỗi tự đẳng cấu của $S_n$ đều là tự đẳng cấu trong không? Một tự đẳng cấu trong biến các chuyển vị thành các chuyển vị. Bổ đề tiếp theo nói rằng tính chất này là đủ. Phần thứ hai của nó là cùng một mệnh đề cho $A_n$ và các 3-chu trình.

::: lemma lem:gfit-transpositions (Chuyển vị và 3-chu trình) {lean="none: không có trong Mathlib"}

1. Cho $n \ge 3$, và cho $\alpha$ là một tự đẳng cấu của $S_n$ biến các chuyển vị thành các chuyển vị. Khi đó $\alpha$ là một tự đẳng cấu trong.
2. Cho $n \ge 4$, và cho $\alpha$ là một tự đẳng cấu của $A_n$ biến các 3-chu trình thành các 3-chu trình. Khi đó có một $g \in S_n$ sao cho $\alpha(x) = gxg^{-1}$ với mọi $x \in A_n$.
:::

::: proof
*Phần 1.* Với $2 \le i \le n$, cho $t_i = \alpha((1\ i))$. Với $i \ne j$, các chuyển vị $(1\ i)$ và $(1\ j)$ không giao hoán, nên $t_i$ và $t_j$ có đúng một điểm chung. Cho $t_2 = (a\ b_2)$ và $t_3 = (a\ b_3)$. Ta khẳng định rằng mọi $t_i$ đều chứa $a$. Nếu $t_i$ không chứa $a$, thì nó phải là $(b_2\ b_3) = t_2t_3t_2$. Nhưng đây là $\alpha((1\ 2)(1\ 3)(1\ 2)) = \alpha((2\ 3))$, và $(1\ i) \ne (2\ 3)$. Vậy $t_i = (a\ b_i)$ với mọi $i$, và các điểm $a, b_2, \dots, b_n$ khác nhau. Cho $g(1) = a$ và $g(i) = b_i$. Khi đó $\alpha$ và phép liên hợp bởi $g$ bằng nhau trên mọi $(1\ i)$. Các chuyển vị này sinh ra $S_n$, vì $(i\ j) = (1\ i)(1\ j)(1\ i)$ và theo @prop:alt-transpositions-generate.

*Phần 2.* Cho $x_i = (1\ 2\ i)$ và $y_i = \alpha(x_i)$ với $3 \le i \le n$. Với $i \ne j$, ta có $x_ix_j = (1\ i)(2\ j)$, nên $y_iy_j$ có cấp 2. Khi nào tích của hai 3-chu trình $y, z$ có cấp 2? Nếu chúng không có điểm chung nào, tích có cấp 3. Nếu chúng có một điểm chung, tích là một 5-chu trình. Nếu chúng có cùng ba điểm, tích là $1$ hoặc một 3-chu trình. Vậy chúng có hai điểm chung. Bây giờ $(a\ b\ c)(a\ b\ d) = (a\ c)(b\ d)$ có cấp 2, còn $(a\ b\ c)(b\ a\ d) = (a\ d\ c)$ thì không. Vậy có các điểm $a, b$ sao cho cả $y$ và $z$ đều biến $a$ thành $b$.

Cho $y_3 = (a\ b\ c_3)$ và $y_4 = (a\ b\ c_4)$. Ta khẳng định rằng $y_i$ biến $a$ thành $b$ với mọi $i$. Giả sử $y_i$ không như thế, với một $i \ge 5$ nào đó. Hãy so sánh nó với $y_3$: nó biến $b$ thành $c_3$ hoặc biến $c_3$ thành $a$. Hãy so sánh nó với $y_4$: nó biến $b$ thành $c_4$ hoặc biến $c_4$ thành $a$. Vì $c_3 \ne c_4$, nó không thể biến $b$ thành cả hai điểm, và cũng không thể biến cả hai điểm thành $a$. Vậy một trong hai điểm $c_3, c_4$ là ảnh của $b$, và điểm kia được biến thành $a$. Khi đó $y_i$ di chuyển bốn điểm $a, b, c_3, c_4$, điều này không thể xảy ra với một 3-chu trình.

Vậy $y_i = (a\ b\ c_i)$ với mọi $i$. Cho $g(1) = a$, $g(2) = b$ và $g(i) = c_i$. Khi đó $\alpha$ và phép liên hợp bởi $g$ bằng nhau trên mọi $x_i$. Các $x_i$ sinh ra $A_n$. Thật vậy, mỗi hoán vị chẵn là tích của một số chẵn các chuyển vị $(1\ i)$, nên nó là tích của các phần tử $(1\ i)(1\ j)$. Ta có $(1\ i)(1\ 2) = x_i$ với $i \ge 3$, và $(1\ i)(1\ j) = (1\ i)(1\ 2) \cdot (1\ 2)(1\ j) = x_ix_j^{-1}$ với $i, j \ge 3$. Cuối cùng, $(1\ 2)(1\ j) = x_j^{-1}$.
:::

Vậy ta hỏi những tự đẳng cấu nào không giữ nguyên lớp các chuyển vị. Một tự đẳng cấu biến một lớp các phần tử cấp 2 thành một lớp các phần tử cấp 2 có cùng cỡ.

::: theorem thm:gfit-aut-symmetric (Các tự đẳng cấu của $S_n$) {lean="none: không có trong Mathlib"}
Cho $n \ne 2$ và $n \ne 6$. Khi đó $g \mapsto c_g$ là một đẳng cấu từ $S_n$ đến $\operatorname{Aut}(S_n)$.
:::

::: proof
Với $n = 1$, cả hai nhóm là $1$. Cho $n \ge 3$. Một phần tử giao hoán với $(i\ j)$ biến tập $\{i, j\}$ thành chính nó. Nếu điều này đúng với mọi cặp, thì phần tử đó giữ cố định $\{i, j\} \cap \{i, k\} = \{i\}$ với mọi $i$. Vậy $Z(S_n) = 1$, và ánh xạ $g \mapsto c_g$ là đơn ánh.

Cho $\alpha$ là một tự đẳng cấu của $S_n$. Nó biến tập các chuyển vị thành một lớp các phần tử cấp 2, tức là thành tập các tích của $m$ chuyển vị rời nhau, với một $m \ge 1$ nào đó mà $2m \le n$. Ta so sánh các cỡ bằng @prop:alt-class-size:
$$
\frac{n(n-1)}{2} = \frac{n!}{2^m \, m! \, (n-2m)!} , \quad \text{tức là} \quad (n-2)(n-3) \cdots (n-2m+1) = 2^{m-1} \, m! .
$$ {#eq:gfit-class-sizes}
Giả sử $m \ge 2$. Vế trái là một tích của $2m - 2$ số nguyên liên tiếp, và số cuối cùng là $n - 2m + 1 \ge 1$. Vậy nó ít nhất là $(2m-2)!$.

- Với $m = 2$, ta cần $(n-2)(n-3) = 4$. Các tích của hai số nguyên dương liên tiếp là $2, 6, 12, \dots$, nên điều này không thể xảy ra.
- Với $m = 3$, ta cần $(n-2)(n-3)(n-4)(n-5) = 24$. Điều này đúng với $n = 6$, và với $n$ lớn hơn thì vế trái lớn hơn. Ta đã loại trừ $n = 6$.
- Với $m \ge 4$, ta có $(2m-2)! > 2^{m-1}m!$. Với $m = 4$, đó là $720 > 192$. Từ $m$ đến $m + 1$, vế trái được nhân với $2m(2m-1)$, còn vế phải chỉ được nhân với $2(m+1)$. Vậy không có nghiệm nào.

Do đó $m = 1$, và $\alpha$ là một tự đẳng cấu trong theo @lem:gfit-transpositions.
:::

Trường hợp $n = 2$ là một ngoại lệ nhỏ, vì $S_2$ là abel và chỉ có tự đẳng cấu tầm thường. Trường hợp $n = 6$ là một ngoại lệ thực sự. Lớp của 15 chuyển vị và lớp của 15 tích của ba chuyển vị có cùng cỡ, và có một tự đẳng cấu đổi chỗ chúng.

## Tự đẳng cấu ngoài của $S_6$

Ta cần một cách thứ hai để $S_6$ tác động lên sáu đối tượng. Các tên gọi của Sylvester có ích ở đây. Một *cặp điểm* (duad) là một cặp gồm hai trong sáu điểm, và có 15 cặp điểm. Một *bộ ghép cặp* (syntheme) là một tập gồm ba cặp điểm rời nhau, nên nó là một cách ghép các điểm thành cặp. Ta viết $12|34|56$. Có $5 \cdot 3 = 15$ bộ ghép cặp. Một **hệ năm bộ ghép cặp** (synthematic total) là một tập gồm năm bộ ghép cặp chứa mỗi cặp điểm đúng một lần. Hãy nghĩ đến sáu đội đấu với nhau, hai đội bất kỳ gặp nhau một lần, trong năm vòng. Với các điểm $1, \dots, 6$, một hệ là
$$
12|34|56, \quad 13|25|46, \quad 14|26|35, \quad 15|24|36, \quad 16|23|45 .
$$ {#eq:gfit-total}

::: theorem thm:gfit-s6 (Tự đẳng cấu ngoài của $S_6$) {lean="none: không có trong Mathlib"}
Có đúng sáu hệ năm bộ ghép cặp. Tác động của $S_6$ lên chúng cho một đẳng cấu từ $S_6$ đến nhóm mọi hoán vị của sáu hệ. Ta đánh số các hệ và được một tự đẳng cấu $\varphi$ của $S_6$. Nó biến các chuyển vị thành các tích của ba chuyển vị rời nhau, nên nó không phải là tự đẳng cấu trong. Hơn nữa,
$$
|\operatorname{Aut}(S_6) : \operatorname{Inn}(S_6)| = 2 \quad \text{và} \quad |\operatorname{Aut}(S_6)| = 1440 .
$$ {#eq:gfit-aut-s6}
:::

Trước hết ta đếm các hệ: hai bộ ghép cặp rời nhau xác định một hệ. Sau đó ta xem một chuyển vị làm gì với các hệ. Phần còn lại suy ra từ các nhóm con chuẩn tắc của $S_6$ và từ cỡ của các lớp của nó.

::: proof
*Bước 1: các bộ ghép cặp rời nhau.* Ta gọi hai bộ ghép cặp là rời nhau nếu chúng không có cặp điểm chung nào. Một cặp điểm nằm trong ba bộ ghép cặp. Nếu hai bộ ghép cặp có hai cặp điểm chung, thì chúng bằng nhau. Vậy một bộ ghép cặp $s$ có đúng một cặp điểm chung với $3 \cdot 2 = 6$ bộ khác, và nó rời với $15 - 1 - 6 = 8$ bộ.

*Bước 2: hai bộ ghép cặp rời nhau $s$, $s'$ nằm trong đúng một hệ.* Nối các điểm bằng sáu cặp điểm của $s$ và $s'$. Mỗi điểm nằm trong một cặp điểm của mỗi loại, nên ta được các đường khép kín có độ dài chẵn. Độ dài 2 sẽ là một cặp điểm chung. Vậy các độ dài ít nhất là 4, và khả năng duy nhất là một lục giác. Ta đánh số các điểm vòng quanh nó sao cho $s = 12|34|56$ và $s' = 23|45|16$.

Còn lại chín cặp điểm: các đường chéo dài $14$, $25$, $36$ và các đường chéo ngắn $13$, $35$, $15$, $24$, $46$, $26$. Một hệ chứa $s$ và $s'$ gồm thêm ba bộ ghép cặp nữa, và ba bộ này dùng mỗi cặp trong chín cặp điểm này một lần. Giả sử một trong ba bộ chứa hai đường chéo dài. Khi đó nó là $14|25|36$, và các đường chéo ngắn phải cho hai bộ còn lại. Điều này không thể xảy ra, vì mỗi đường chéo ngắn nối hai điểm lẻ hoặc hai điểm chẵn, và có ba điểm lẻ. Vậy mỗi bộ trong ba bộ ghép cặp chứa một đường chéo dài và hai đường chéo ngắn. Khi đó chỉ còn
$$
14|26|35, \quad 25|13|46, \quad 36|15|24 ,
$$ {#eq:gfit-three-synthemes}
vì với $14$, các cách ghép khác có thể có là $25|36$, gồm các đường chéo dài, và $23|56$, gồm các cặp điểm của $s'$ và $s$. Tương tự, ta tìm được cách ghép cho $25$ và $36$. Ba bộ ghép cặp trong @eq:gfit-three-synthemes dùng mỗi cặp trong chín cặp điểm một lần. Vậy cùng với $s$ và $s'$, chúng tạo thành một hệ, và đó là hệ duy nhất.

*Bước 3: sáu hệ.* @fig:gfit-totals cho thấy chúng. Có $15 \cdot 8 = 120$ cặp có thứ tự gồm hai bộ ghép cặp rời nhau. Mỗi hệ chứa $5 \cdot 4 = 20$ cặp như thế, và mỗi cặp nằm trong một hệ. Vậy số hệ là $120/20 = 6$.

*Bước 4: tác động của $\tau = (1\ 2)$.* Cho $X$ là một hệ. Nó chứa một bộ ghép cặp $s'$ mà trong đó $1$ và $2$ không được ghép với nhau, nên $s' = 1a|2b|cd$. Khi đó $\tau$ biến $s'$ thành $1b|2a|cd$. Đây là một bộ ghép cặp khác, và nó có cặp điểm $cd$ chung với $s'$. Hai bộ ghép cặp khác nhau của một hệ thì rời nhau, nên $\tau(s') \notin X$ và $\tau(X) \ne X$. Vậy $\tau$ không giữ cố định hệ nào. Vì $\tau^2 = 1$, nó tác động lên sáu hệ như một tích của ba chuyển vị rời nhau.

*Bước 5: tác động là trung thành.* Hạt nhân là một nhóm con chuẩn tắc của $S_6$ không chứa $\tau$. Theo @cor:alt-normal-sn, nó là $1$ hoặc $A_6$. Lấy $\rho = (1\ 2)(3\ 4) \in A_6$ và một hệ $X$ chứa $15|26|34$. Khi đó $\rho$ biến bộ ghép cặp này thành $25|16|34$, một bộ khác và có cặp điểm $34$ chung với nó. Như trong Bước 4, ta được $\rho(X) \ne X$. Vậy hạt nhân không phải là $A_6$, và nó là $1$. Nhóm mọi hoán vị của sáu hệ có cấp $720 = |S_6|$. Vậy tác động là một đẳng cấu. Một cách đánh số các hệ đồng nhất nhóm này với $S_6$, và ta được $\varphi$. Một tự đẳng cấu trong biến $\tau$ thành một chuyển vị, nên $\varphi$ không phải là tự đẳng cấu trong theo Bước 4.

*Bước 6: chỉ số là 2.* Các phần tử cấp 2 trong $S_6$ tạo thành ba lớp: 15 chuyển vị, 45 tích của hai chuyển vị rời nhau và 15 tích của ba chuyển vị rời nhau. Một tự đẳng cấu hoán vị các lớp này, và nó giữ nguyên lớp có cỡ 45. Theo Bước 4, $\varphi$ đổi chỗ hai lớp kia. Cho $\alpha$ là một tự đẳng cấu bất kỳ. Nếu nó biến các chuyển vị thành các chuyển vị, thì nó là một tự đẳng cấu trong theo @lem:gfit-transpositions. Nếu không, thì $\varphi\alpha$ biến các chuyển vị thành các chuyển vị. Vậy $\varphi\alpha$ là một tự đẳng cấu trong và $\alpha \in \varphi^{-1}\operatorname{Inn}(S_6)$. Do đó có đúng hai lớp kề của $\operatorname{Inn}(S_6) \cong S_6$, và $|\operatorname{Aut}(S_6)| = 2 \cdot 720$.
:::

::: figure fig:gfit-totals {fig=a15-gfit-totals width=1.0}
Sáu hệ năm bộ ghép cặp của các điểm $1, \dots, 6$. Trong mỗi khung, năm bộ ghép cặp có năm kiểu nét vẽ khác nhau. Các đường đậm là bộ ghép cặp chứa cặp điểm $12$. Bộ này giống nhau trong hai khung của mỗi cột, và $(1\ 2)$ đổi chỗ hai hệ đó.
:::

::: example ex:gfit-totals (Ba ảnh)
@fig:gfit-totals cho thấy các hệ $X_1, X_2$ ở cột thứ nhất, $X_3, X_4$ ở cột thứ hai và $X_5, X_6$ ở cột thứ ba. Chuyển vị $(1\ 2)$ đổi chỗ hai hệ trong mỗi cột, nên $\varphi((1\ 2)) = (1\ 2)(3\ 4)(5\ 6)$. Với cùng cách đánh số, $\varphi((1\ 2)(3\ 4)(5\ 6)) = (1\ 2)$. 3-chu trình $(1\ 2\ 3)$ trở thành $(1\ 4\ 5)(2\ 6\ 3)$, nên $\varphi$ cũng đổi chỗ 40 chu trình độ dài 3 với 40 tích của hai 3-chu trình rời nhau. Chương trình tính ảnh của cả 720 phần tử. Nó cũng tìm thấy rằng $\varphi$ đổi chỗ 120 chu trình độ dài 6 với 120 tích của một 3-chu trình và một chuyển vị rời với nó, và rằng $\varphi$ giữ nguyên mỗi lớp còn lại.
:::

Cho $H$ là nhóm con ổn định của một hệ. Nó có chỉ số 6 trong $S_6$, và nó đẳng cấu với $S_5$. Theo Bước 4, nó không chứa chuyển vị nào. Vậy nó không phải là nhóm con ổn định của một điểm, hơn nữa nó bắc cầu trên sáu điểm. Thật vậy, một nhóm con có một quỹ đạo gồm $j < 6$ điểm thì có nhiều nhất $j! \, (6-j)!$ phần tử. Số này nhỏ hơn 120, trừ khi $j = 1$ hoặc $j = 5$, và khi đó nhóm con sẽ là nhóm con ổn định của một điểm.

## Các nhóm phía trên $A_6$

::: example ex:gfit-a6 (Các nhóm giữa $A_6$ và nhóm tự đẳng cấu của nó)
Cho $A = \operatorname{Aut}(A_6)$. Nhóm $S_6$ tác động lên $A_6$ bằng phép liên hợp, và không có phần tử nào ngoài $1$ tác động như phép đồng nhất. Tự đẳng cấu $\varphi$ của $S_6$ biến $A_6$ thành chính nó, vì $A_6$ là nhóm con duy nhất có chỉ số 2 (@cor:alt-normal-sn).

Các phần tử cấp 3 trong $A_6$ tạo thành hai lớp, mỗi lớp 40 phần tử: các 3-chu trình, và các tích của hai 3-chu trình rời nhau. Vậy một tự đẳng cấu của $A_6$ giữ nguyên hai lớp này hoặc đổi chỗ chúng. Nếu nó giữ nguyên chúng, thì nó là phép liên hợp bởi một phần tử của $S_6$ (@lem:gfit-transpositions). Vì $\varphi$ đổi chỗ chúng (@ex:gfit-totals), $S_6$ có chỉ số 2 trong $A$, và $|A| = 1440$.

144 chu trình độ dài 5 cũng tạo thành hai lớp trong $A_6$, mỗi lớp 72 phần tử (@prop:alt-class-split). Phép liên hợp bởi một chuyển vị đổi chỗ hai lớp này. Vậy $A$ tác động lên hai cặp lớp, và ta được một đồng cấu $A \to \mathbb{Z}/2 \times \mathbb{Z}/2$. Nó là toàn ánh, vì chuyển vị chỉ đổi chỗ hai lớp của cặp thứ hai, còn $\varphi$ đổi chỗ hai lớp của cặp thứ nhất. Hạt nhân có chỉ số 4 và chứa $\operatorname{Inn}(A_6)$, nhóm này cũng có chỉ số 4. Do đó $\operatorname{Out}(A_6) \cong \mathbb{Z}/2 \times \mathbb{Z}/2$.

Vậy có đúng ba nhóm cấp 720 nằm giữa $A_6$ và $A$. Nhóm $S_6$ giữ nguyên hai lớp các phần tử cấp 3. Nhóm thứ hai giữ nguyên hai lớp các 5-chu trình, và nhóm thứ ba đổi chỗ hai lớp trong cả hai cặp. Chúng được biết đến dưới các tên $\mathrm{PGL}_2(9)$ và $M_{10}$, điều mà ta không chứng minh ở đây. Chương trình liệt kê cấp của các phần tử ở ngoài $A_6$, xem @fig:gfit-almost-simple. Trong $M_{10}$, không có phần tử nào ở ngoài $A_6$ có cấp 2. Vậy $M_{10}$ không phải là tích nửa trực tiếp của $A_6$ với một nhóm cấp 2.
:::

::: figure fig:gfit-almost-simple {fig=a15-gfit-almost-simple width=0.8}
Năm nhóm từ $A_6$ đến nhóm tự đẳng cấu của nó. Mỗi đường có nghĩa là chỉ số 2. Dưới mỗi nhóm trong ba nhóm ở giữa là cấp của các phần tử của nó ở ngoài $A_6$.
:::

Cả năm nhóm trong hình đều là hầu đơn với $F^* \cong A_6$. Nhóm $\operatorname{Out}(A_6)$ giải được, như giả thuyết Schreier nói. Với các nhóm thay phiên $A_n$ khác mà $n \ge 5$, nhóm tự đẳng cấu ngoài có cấp 2. Điều này suy ra từ phần thứ hai của @lem:gfit-transpositions và một phép đếm các phần tử cấp 3. Trong @exr:gfit-aut-a5, bạn làm trường hợp $n = 5$.

::: check chk:gfit-almost-simple
1. Những nhóm nào trong các nhóm $S_5$, $S_5 \times \mathbb{Z}/2$, $A_5 \wr \mathbb{Z}/2$ và $S_6$ là hầu đơn?
2. Nhóm $\operatorname{Aut}(A_5)$ có cấp 120. Tìm cấp của $\operatorname{Aut}(A_5 \times A_5)$.
3. Bộ ghép cặp $12|34|56$ nằm trong hai hệ. Một hệ là @eq:gfit-total. Tìm hệ còn lại.
:::
