---
title: "Độ đo vô hạn"
source: content/N16-ergodic-theory/02-recurrence/07-prc-infinite.md
source_hash: "3fcbc612"
translator: agent
reviewed_by: ""
---

Trong mục này $\mu$ là một độ đo σ-hữu hạn (@def:salg-measure), có thể với $\mu(X) = \infty$, và $T \colon X \to X$ đo được và thỏa mãn $\mu(T^{-1}A) = \mu(A)$ với mỗi $A \in \mathcal{B}$. Bây giờ không gian có thể chứa vô hạn tập rời nhau có cùng độ đo.

::: definition def:prc-wandering (Tập lang thang và ánh xạ không tiêu tán)
Một **tập lang thang** là một tập $W \in \mathcal{B}$ mà $W, T^{-1}W, T^{-2}W, \dots$ đôi một rời nhau. Ánh xạ $T$ là một **ánh xạ không tiêu tán** (tiếng Anh: conservative) nếu mỗi tập lang thang là một tập không.
:::

Nếu $\mu(X) = 1$ thì mỗi ánh xạ bảo toàn $\mu$ là không tiêu tán. Nếu $T$ không tiêu tán thì chứng minh của @thm:prc-poincare dùng được mà không cần thay đổi gì, vì tập $B$ trong đó là tập lang thang.

::: theorem thm:prc-hopf (Hopf)
Cho $T$ bảo toàn độ đo σ-hữu hạn $\mu$. Khi đó $X$ là hợp rời của hai tập $C$ và $D$ như sau. Tập $D$ là một hợp đếm được các tập lang thang, còn $C$ không chứa tập lang thang nào có độ đo dương. Hai tập này là duy nhất, sai khác các tập không, và:

1. Ta có $T^{-1}C = C$ và $T^{-1}D = D$, sai khác các tập không.
2. Với mỗi $A \in \mathcal{B}$, hầu mọi điểm của $A \cap C$ quay lại $A$ vô hạn lần.
3. Nếu $T$ khả nghịch thì có một tập lang thang $W$ sao cho $D$ là hợp rời của các tập $T^n W$, $n \in \mathbb{Z}$, sai khác một tập không.
:::

Đây là **phân tích Hopf** của $T$ thành phần không tiêu tán $C$ và phần tiêu tán $D$. Chỉ phần 3 cần ánh xạ ngược, và @exr:prc-conservative chứng minh phần đó. Với các phần còn lại, ta lấy một hợp lớn nhất của các tập lang thang, đo bằng một độ đo hữu hạn.

::: proof
*Tập $D$.* Cho $X$ là hợp rời của các tập $X_1, X_2, \dots$ có độ đo hữu hạn. Khi đó $\nu(E) = \sum_j 2^{-j} \frac{\mu(E \cap X_j)}{1 + \mu(X_j)}$ là một độ đo hữu hạn có cùng các tập không như $\mu$. Cho $s$ là cận trên đúng của $\nu(E)$ trên mọi hợp đếm được $E$ của các tập lang thang, và chọn các hợp $D_i$ như vậy với $\nu(D_i) \to s$. Khi đó $D = \bigcup_i D_i$ là một hợp như vậy với $\nu(D) = s$. Nếu $C = X \setminus D$ chứa một tập lang thang $W$ có độ đo dương thì ta sẽ có $\nu(D \cup W) > s$.

*Tính duy nhất.* Cho $C', D'$ là một cặp khác như vậy. Một tập con của một tập lang thang là tập lang thang. Vậy $C \cap D'$ là một hợp đếm được các tập con lang thang của $C$, tức một tập không. Tập $C' \cap D$ cũng thế.

*Phần 1.* Nếu $W$ là tập lang thang thì $T^{-1}W$ là tập lang thang. Vậy $T^{-1}D \subseteq D$, sai khác một tập không. Còn phải chứng minh rằng $D \cap T^{-1}C$ là một tập không. Cho $A \subseteq C$ có độ đo hữu hạn, và cho $F = D \cap T^{-1}A$. Sai khác một tập không, một điểm $x \in T^{-n}F$ có $T^j x \in D$ với $0 \le j \le n$, và $T^{n+1}x \in A \subseteq C$. Vậy $x \in E_{n+1}$ theo ký hiệu của @eq:prc-entry-sets, và $\mu(F) = \mu(T^{-n}F) \le \mu(E_{n+1})$. Theo @eq:prc-entry-sum cho cả tập $A$, $\mu(E_{n+1}) = \mu(A \cap \{ r_A > n + 1 \})$, và đại lượng này dần tới $\mu( A \cap \{ r_A = \infty \} )$. Tập cuối cùng là một tập con lang thang của $C$, nên $\mu(F) = 0$. Vì $C$ là một hợp đếm được các tập $A$ như vậy, ta được điều phải chứng minh.

*Phần 2.* Cho $A' = A \cap C$ và $B = A' \setminus \bigcup_{n \ge 1} T^{-n}A'$. Đây là một tập con lang thang của $C$, nên $\mu(B) = 0$. Một điểm của $A'$ chỉ quay lại $A'$ hữu hạn lần thì thuộc $\bigcup_{n \ge 0} T^{-n}B$, một tập không.
:::

Với $x \mapsto x + 1$ ta có thể lấy $W = [0, 1)$, và $C = \emptyset$ (@fig:prc-hopf). Nhưng một ánh xạ bảo toàn một độ đo vô hạn vẫn có thể không tiêu tán.

::: example ex:prc-boole (Ánh xạ Boole)
Cho $Tx = x - \frac1x$ với $x \ne 0$, và $T0 = 0$. Hai nghiệm của $x - \frac1x = y$ là các nghiệm của $x^2 - yx - 1 = 0$. Một nghiệm âm, một nghiệm dương, cả hai đều tăng theo $y$, và tổng của chúng là $y$. Vậy nghịch ảnh của $[a, b]$ gồm hai khoảng có tổng độ dài $b - a$, không kể điểm $0$. Do đó $T$ bảo toàn độ đo Lebesgue $m$, trước hết của các khoảng rồi của mọi tập Borel (@prop:salg-sigma-finite-uniqueness).

Cho $A = [-1, 1]$. Nếu $x > 1$ thì $0 < Tx < x$. Quỹ đạo không thể ở mãi phía trên $1$, vì giới hạn $L \ge 1$ của nó sẽ thỏa mãn $L = L - \frac1L$. Vậy nó đi vào $A$. Theo tính đối xứng, điều đó cũng đúng với $x < -1$, nên *mỗi* quỹ đạo ghé thăm $A$ vô hạn lần. Bây giờ cho $W$ là tập lang thang. Với mỗi $N$
$$ \int_W \sum_{n=0}^{N} 1_A(T^n x) \, dm = \sum_{n=0}^N m(W \cap T^{-n}A) = \sum_{n=0}^N m( T^{-(N-n)}W \cap T^{-N}A ) \le m(T^{-N}A) = 2 , $$
vì các tập $T^{-(N-n)}W$ rời nhau. Khi $N \to \infty$, tổng ở vế trái dần tới $\infty$ tại mỗi điểm. Vậy $m(W) = 0$, và $T$ không tiêu tán.
:::

::: figure fig:prc-hopf {fig=n16-prc-hopf width=0.95}
Hai ánh xạ của đường thẳng bảo toàn độ dài. (a) $x \mapsto x + 1$: tập $W = [0, 1)$ là tập lang thang, và một quỹ đạo đi xa dần khỏi nó. (b) Ánh xạ Boole: $55$ bước của một quỹ đạo, với mười lần ghé thăm $[-1, 1]$.
:::

::: pitfall pit:prc-infinite (Quay lại mà không có thời gian trung bình)
Trong một hệ không tiêu tán, thời gian quay lại trung bình có thể vô hạn. Với ánh xạ Boole và $A = [-1, 1]$, chứng minh của @thm:prc-kac vẫn đúng, vì $\mu(E_n) \to 0$ theo @eq:prc-entry-sum. Nó cho $\int_A r_A \, dm = m(\mathbb{R}) = \infty$.
:::

::: check chk:prc-infinite
1. Tìm $C$ và $D$ cho ánh xạ $T(x, y) = (x + y, y)$ của $\mathbb{R}^2$ với độ đo Lebesgue.
2. Một tập không gặp nghịch ảnh nào trong các nghịch ảnh $T^{-1}W, T^{-2}W, \dots$ của nó có luôn là tập lang thang không?
:::
