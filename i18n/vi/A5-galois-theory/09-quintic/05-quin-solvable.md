---
title: Các đa thức bậc năm giải được
source: content/A5-galois-theory/09-quintic/05-quin-solvable.md
source_hash: "7a093879"
translator: agent
reviewed_by: ""
---

Một số đa thức bậc năm trên $\mathbb{Q}$ giải được bằng căn thức. Đa thức $x^5 - 2$ là một ví dụ, với nhóm $F_{20}$ (@prop:kumm-x5-minus-2). Mục này tìm mọi nhóm mà một đa thức bậc năm bất khả quy có thể có, và đọc ra những đa thức bậc năm nào giải được.

## Nhóm con bắc cầu

::: definition def:quin-transitive-subgroup (Nhóm con bắc cầu)
Một nhóm con $G$ của $S_n$ là một **nhóm con bắc cầu** khi nó tác động bắc cầu lên $\{1, \dots, n\}$: với mọi $i$ và $j$, có một $\sigma \in G$ thỏa $\sigma(i) = j$.
:::

::: lean def:quin-transitive-subgroup
:::

Nhóm Galois của một đa thức bất khả quy bậc $n$ là một nhóm con bắc cầu của $S_n$, một khi các nghiệm đã được đánh số (@prop:ftgt-transitive). Đánh số lại các nghiệm thay $G$ bằng một liên hợp $\pi G \pi^{-1}$, nên nhóm của một đa thức được xác định sai khác một phép liên hợp trong $S_n$.

Để gọi tên các nhóm con của $S_5$, ta đánh số các điểm là $0, 1, 2, 3, 4$ và đọc chúng như các phần tử của $\mathbb{Z}/5$. Các ánh xạ $k \mapsto ak + b$ với $a \in (\mathbb{Z}/5)^\times$ và $b \in \mathbb{Z}/5$ lập thành một nhóm $F_{20}$ cấp 20. Nó chứa các nhóm con sau:

- các phép tịnh tiến $k \mapsto k + b$, một nhóm cyclic $C_5$ sinh bởi $(0\ 1\ 2\ 3\ 4)$;
- các ánh xạ $k \mapsto \pm k + b$, một nhóm nhị diện $D_5$ cấp 10, nhóm các phép đối xứng của một ngũ giác đều có các đỉnh $0, \dots, 4$;
- toàn bộ $F_{20}$, sinh bởi các phép tịnh tiến và $k \mapsto 2k$, tức là 4-chu trình $(1\ 2\ 4\ 3)$.

::: theorem thm:quin-transitive-s5 (Các nhóm con bắc cầu của $S_5$) {lean="none: phát biểu là một phân loại các nhóm con của S_5 sai khác liên hợp, một phép tính được để lại cho một lượt sau"}
Mọi nhóm con bắc cầu của $S_5$ liên hợp với đúng một trong các nhóm $C_5$, $D_5$, $F_{20}$, $A_5$ và $S_5$, có cấp lần lượt là 5, 10, 20, 60 và 120. Ba nhóm đầu giải được, còn $A_5$ và $S_5$ không giải được.
:::

::: proof
Cho $G$ bắc cầu. Quỹ đạo của 0 có 5 điểm, nên 5 chia hết $\lvert G\rvert$ theo định lý quỹ đạo-nhóm con ổn định (@thm:act-orbit-stabilizer). Vì 25 không chia hết 120, một 5-nhóm con Sylow $P$ của $G$ có cấp 5, và $P$ sinh bởi một 5-chu trình. Liên hợp $G$, ta có thể lấy $P = C_5$. Theo định lý Sylow thứ ba (@thm:syl-third), số $n_5$ các 5-nhóm con Sylow của $G$ là $1 \bmod 5$ và chia hết $\lvert G\rvert/5$, một ước của 24. Vậy $n_5$ là 1 hoặc 6.

Giả sử $n_5 = 1$. Khi đó $P$ chuẩn tắc trong $G$, nên $G$ nằm trong chuẩn hóa tử $N$ của $P$ trong $S_5$. Nhóm $S_5$ có 24 5-chu trình, bốn trong mỗi nhóm con cấp 5, nên nó có 6 nhóm con như vậy. Chúng đều liên hợp (@thm:syl-second), nên $N$ có chỉ số 6 và cấp 20. Mỗi ánh xạ $k \mapsto ak + b$ liên hợp các phép tịnh tiến thành các phép tịnh tiến, nên $F_{20} \subseteq N$, và các cấp cho $N = F_{20}$. Thương $F_{20}/C_5$ là nhóm cyclic cấp 4, sinh bởi ảnh của $k \mapsto 2k$. Vậy các nhóm con nằm giữa $C_5$ và $F_{20}$ là $C_5$, $D_5$ và $F_{20}$, có chỉ số 4, 2 và 1.

Giả sử $n_5 = 6$. Khi đó 6 chia hết $\lvert G\rvert$, vì $n_5$ là một chỉ số trong $G$. Cùng với 5, điều này cho $30 \mid \lvert G\rvert$, nên $\lvert G\rvert$ là 30, 60 hoặc 120. Một nhóm con cấp 60 có chỉ số 2, nên nó chuẩn tắc, và nó là $A_5$ (@cor:alt-normal-sn). Nếu $\lvert G\rvert = 30$, thì $G \cap A_5$ có cấp 30 hoặc 15. Cấp 30 là chỉ số 2 trong $A_5$, và một nhóm con chuẩn tắc của nhóm đơn $A_5$ (@thm:alt-a5-simple) không thể có chỉ số 2. Một nhóm cấp 15 là cyclic theo các định lý Sylow, và $A_5$ không có phần tử cấp 15. Vậy $\lvert G\rvert = 30$ là không thể.

Năm nhóm có cấp khác nhau, nên không có hai nhóm nào liên hợp với nhau. Trong $F_{20}$, dây chuyền $\{e\} \subseteq C_5 \subseteq F_{20}$ có các thương abel $C_5$ và $C_4$, nên $F_{20}$ và các nhóm con của nó giải được. Các nhóm $A_5$ và $S_5$ không giải được (@thm:solv-sn).
:::

@fig:quin-s5-transitive vẽ năm nhóm cùng với bậc của các trường cố định của một nghiệm. Nếu $\alpha$ là một nghiệm và $G$ là nhóm, thì trường $\mathbb{Q}(\alpha)$ có bậc 5, và trường phân rã $L$ có bậc $\lvert G\rvert$, nên $[L : \mathbb{Q}(\alpha)]$ là 1, 2, 4, 12 hoặc 24.

::: figure fig:quin-s5-transitive {fig=a5-quin-s5-transitive width=0.9}
Năm nhóm con bắc cầu của $S_5$ sai khác liên hợp, sắp theo quan hệ bao hàm. Bên cạnh mỗi nhóm là cấp của nó và bậc $[L : \mathbb{Q}(\alpha)]$ của một đa thức bậc năm có nhóm đó. Ba nhóm được tô bóng nằm trong $F_{20}$ và giải được. $A_5$ và $S_5$ thì không.
:::

::: proposition prop:quin-f20-solvable (Các đa thức bậc năm giải được) {lean="none: phát biểu cần tiêu chuẩn Galois theo cả hai chiều, và Mathlib chỉ chứng minh một chiều"}
Cho $f \in \mathbb{Q}[x]$ bất khả quy bậc 5. Khi đó $f$ giải được bằng căn thức đúng khi nhóm Galois của nó liên hợp với một nhóm con của $F_{20}$.
:::

::: proof
Theo @thm:kumm-criterion, $f$ giải được bằng căn thức đúng khi nhóm $G$ của nó giải được. Theo @thm:quin-transitive-s5, $G$ liên hợp với một trong năm nhóm, và các nhóm giải được là $C_5$, $D_5$ và $F_{20}$, những nhóm nằm trong $F_{20}$.
:::

## Ba đa thức bậc năm giải được

Đa thức $x^5 - 2$ có nhóm $F_{20}$, trường hợp giải được lớn nhất (@prop:kumm-x5-minus-2). Các nghiệm của nó là $\alpha\zeta^k$ với $\alpha = \sqrt[5]{2}$ và $\zeta = e^{2\pi i/5}$. Đánh số nghiệm $\alpha\zeta^k$ bằng $k \in \mathbb{Z}/5$. Tự đẳng cấu với $\alpha \mapsto \alpha\zeta^b$ và $\zeta \mapsto \zeta^a$ gửi nghiệm $k$ thành nghiệm $ak + b$, một phần tử của $F_{20}$.

Đa thức $h = x^5 + x^4 - 4x^3 - 3x^2 + 3x + 1$ có năm nghiệm thực $c_k = 2\cos(2\pi k/11)$ với $k = 1, \dots, 5$. Nó là đa thức tối tiểu của $c_1 = \zeta_{11} + \zeta_{11}^{-1}$ trên $\mathbb{Q}$, trong đó $\zeta_{11} = e^{2\pi i/11}$. Trường phân rã $\mathbb{Q}(c_1)$ của nó là trường con thực của trường chia đường tròn $\mathbb{Q}(\zeta_{11})$, có bậc 5, và nhóm của nó là thương của $(\mathbb{Z}/11)^\times$ theo $\{\pm 1\}$. Thương đó là nhóm cyclic cấp 5, nên nhóm của $h$ là $C_5$. Tự đẳng cấu $\zeta_{11} \mapsto \zeta_{11}^2$ gửi $c_k$ thành $c_{2k}$, đọc với $c_{-k} = c_k$. Vậy nó dời các chỉ số theo $1 \to 2 \to 4 \to 3 \to 5 \to 1$, một 5-chu trình (@fig:quin-cos11).

::: figure fig:quin-cos11 {fig=a5-quin-cos11 width=0.95}
Đa thức bậc năm $x^5 + x^4 - 4x^3 - 3x^2 + 3x + 1$. Trái: đồ thị của nó với năm nghiệm thực $2\cos(2\pi k/11)$. Phải: các căn bậc mười một của đơn vị, ghép cặp bởi phép liên hợp phức, với $c_k = \zeta^k + \zeta^{-k}$ cho $\zeta = e^{2\pi i/11}$. Ánh xạ $\zeta \mapsto \zeta^2$ hoán vị vòng quanh năm cặp theo $1 \to 2 \to 4 \to 3 \to 5$.
:::

Ví dụ thứ ba là $f = x^5 - 5x + 12$. Nó bất khả quy, vì $f(x - 2) = x^5 - 10x^4 + 40x^3 - 80x^2 + 75x - 10$ là đa thức Eisenstein tại 5. Nó có một nghiệm thực, gần $-1.8421$, và hai cặp không thực. Biệt thức của nó (@def:cgal-discriminant) là $64\,000\,000 = 8000^2$, một số chính phương, và nhóm của nó là $D_5$, như biệt thức và giải thức bậc sáu cho thấy trong @ex:cgal-sextic-four. Vậy đa thức bậc năm này giải được bằng căn thức, dù viết các nghiệm ra phải mất một trang căn thức lồng nhau.

Ở đây phép liên hợp là tích của hai chuyển vị. Cùng với một 5-chu trình, nó sinh ra $D_5$, không phải $S_5$. Vậy giả thiết “đúng hai nghiệm không thực” trong @thm:quin-prime-two-nonreal là cần thiết.

## Tiêu chuẩn của Galois

Galois đưa ra một phép thử cho bậc nguyên tố không dùng đến tên nhóm nào [@galois1846]. Ta chứng minh nó cho bậc 5.

::: theorem thm:quin-galois-prime (Tiêu chuẩn của Galois cho bậc 5) {lean="none: phát biểu cần tiêu chuẩn Galois theo cả hai chiều, và Mathlib chỉ chứng minh một chiều"}
Cho $f \in \mathbb{Q}[x]$ bất khả quy bậc 5, với trường phân rã $L$. Các mệnh đề sau tương đương.

1. $f$ giải được bằng căn thức trên $\mathbb{Q}$.
2. $L = \mathbb{Q}(\alpha, \beta)$ với hai nghiệm phân biệt bất kỳ $\alpha$ và $\beta$ của $f$.
3. $L = \mathbb{Q}(\alpha, \beta)$ với hai nghiệm phân biệt $\alpha$ và $\beta$ nào đó của $f$.
:::

::: proof
Cho $G$ là nhóm, tác động lên các nghiệm. Giả sử (1). Theo @prop:quin-f20-solvable, ta có thể đánh số các nghiệm bằng $\mathbb{Z}/5$ sao cho $G \subseteq F_{20}$. Một ánh xạ $k \mapsto ak + b$ có hai điểm bất động $k \neq l$ thì thỏa $a(k - l) = k - l$, nên $a = 1$, và khi đó $b = 0$. Vậy chỉ phần tử đơn vị của $G$ cố định hai nghiệm. Theo định lý cơ bản (@thm:ftgt-fundamental), nhóm con của $G$ cố định $\mathbb{Q}(\alpha, \beta)$ là tập các phần tử cố định $\alpha$ và $\beta$, tức là $\{e\}$. Vậy $\mathbb{Q}(\alpha, \beta) = L$, đó là (2).

Mệnh đề (2) kéo theo (3) ngay lập tức. Giả sử (3). Khi đó $[L : \mathbb{Q}] = [\mathbb{Q}(\alpha, \beta) : \mathbb{Q}(\alpha)]\,[\mathbb{Q}(\alpha) : \mathbb{Q}] \le 4 \cdot 5 = 20$, vì $\beta$ là một nghiệm của $f/(x - \alpha)$, có bậc 4 trên $\mathbb{Q}(\alpha)$. Vậy $\lvert G\rvert \le 20$, và theo @thm:quin-transitive-s5, nhóm là $C_5$, $D_5$ hoặc $F_{20}$ sai khác liên hợp. Nó giải được, và điều đó cho (1).
:::

Với $x^5 - 4x + 2$, trường $\mathbb{Q}(\alpha, \beta)$ có bậc 20, trong khi $L$ có bậc 120. Trong trường hợp giải được, mọi nghiệm là một hàm hữu tỉ của hai nghiệm bất kỳ khác. Galois đã chứng minh điều tương tự cho mỗi bậc nguyên tố $p$, với $F_{20}$ được thay bằng nhóm các ánh xạ $k \mapsto ak + b$ của $\mathbb{Z}/p$, có cấp $p(p - 1)$.

::: check chk:quin-solvable
1. Liệt kê các phần tử của $D_5$ như các ánh xạ $k \mapsto \pm k + b$ của $\mathbb{Z}/5$, và viết $k \mapsto -k$ bằng ký hiệu chu trình.
2. Vì sao $S_4$, tác động lên $\{1, 2, 3, 4\}$ bên trong $S_5$, không là một nhóm con bắc cầu của $S_5$?
3. Nhóm của một đa thức bậc năm bất khả quy có cấp 10. Đa thức bậc năm đó có giải được bằng căn thức không? Có $L = \mathbb{Q}(\alpha, \beta)$ với hai nghiệm không?
:::
