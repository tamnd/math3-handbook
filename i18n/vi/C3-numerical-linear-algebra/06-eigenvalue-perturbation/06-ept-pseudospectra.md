---
title: Giả phổ
source: content/C3-numerical-linear-algebra/06-eigenvalue-perturbation/06-ept-pseudospectra.md
source_hash: "bd3b0e37"
translator: agent
reviewed_by: ""
---

@sec:ept-opening đã hỏi về tập mọi trị riêng của $A + E$ với $E$ nhỏ. Tập đó là giả phổ.

## Ba định nghĩa

Ma trận $(z I - A)^{-1}$ là giải thức của $A$ tại $z$. Tại các trị riêng, ta quy ước $\lVert (z I - A)^{-1} \rVert = \infty$.

::: definition def:ept-pseudospectrum (Giả phổ)
Cho $\varepsilon > 0$. **Giả phổ** $\Lambda_\varepsilon(A)$, hay $\varepsilon$-giả phổ, là tập các $z \in \mathbb{C}$ với $\lVert (z I - A)^{-1} \rVert > 1 / \varepsilon$.
:::

::: lean def:ept-pseudospectrum
:::

::: theorem thm:ept-pseudospectra (Ba định nghĩa tương đương) {lean="none: tập thứ hai cần giá trị kỳ dị nhỏ nhất của zI - A và tập thứ ba cần chuẩn 2 của nhiễu loạn, và Mathlib không có giá trị kỳ dị được sắp thứ tự"}
Với $\varepsilon > 0$, các tập sau bằng nhau:

1. $\Lambda_\varepsilon(A) = \{ z : \lVert (z I - A)^{-1} \rVert > 1 / \varepsilon \}$;
2. $\{ z : \sigma_{\min}(z I - A) < \varepsilon \}$;
3. $\{ z : z \text{ is an eigenvalue of } A + E \text{ for some } E \text{ with } \lVert E \rVert < \varepsilon \}$.
:::

::: proof
Hai tập đầu bằng nhau vì $\lVert M^{-1} \rVert = 1 / \sigma_{\min}(M)$.

Nếu $(A + E) v = z v$ với $\lVert v \rVert = 1$ thì $\sigma_{\min}(z I - A) \le \lVert (z I - A) v \rVert = \lVert E v \rVert < \varepsilon$.

Ngược lại, cho $\sigma = \sigma_{\min}(z I - A) < \varepsilon$ với $(z I - A) v = \sigma u$ với $u$, $v$ đơn vị. Khi đó $E = \sigma u v^{*}$ có chuẩn $\sigma$ và $(A + E) v = A v + (z I - A) v = z v$.
:::

Bộ ba kỳ dị nhỏ nhất của $z I - A$ cho nhiễu nhỏ nhất làm $z$ thành một trị riêng, và nhiễu đó có hạng một. Các tập này mở, và mỗi thành phần chứa một trị riêng (@exr:ept-pseudospectra-components).

::: proposition prop:ept-normal-pseudospectra (Giả phổ của ma trận chuẩn tắc) {lean="none: phần thứ hai và thứ ba cần chuẩn 2 của giải thức qua một cơ sở riêng và số điều kiện của V trong chuẩn 2, và Mathlib không có cận như vậy"}
Với mọi $A$, $\Lambda_\varepsilon(A)$ chứa hợp của các đĩa mở bán kính $\varepsilon$ quanh các trị riêng. Nếu $A$ chuẩn tắc, nó bằng hợp này. Nếu $A = V \Lambda V^{-1}$, nó nằm trong hợp của các đĩa bán kính $\varepsilon \kappa(V)$.
:::

::: proof
Nếu $\lvert z - \lambda_i \rvert < \varepsilon$ thì $z$ là một trị riêng của $A + (z - \lambda_i) I$, và định nghĩa thứ ba áp dụng được. Nếu $A = U \Lambda U^{*}$ với $U$ unita thì $\lVert (z I - A)^{-1} \rVert = \lVert (z I - \Lambda)^{-1} \rVert = 1 / \min_i \lvert z - \lambda_i \rvert$, đại lượng này lớn hơn $1 / \varepsilon$ khi và chỉ khi $z$ nằm trong một trong các đĩa. Khẳng định cuối là định lý Bauer-Fike @eq:ept-bauer-fike áp dụng cho định nghĩa thứ ba.
:::

Với một ma trận không chuẩn tắc, các giả phổ có thể lớn hơn nhiều so với các đĩa này.

## Khối Jordan và ma trận Grcar

Các giả phổ của khối Jordan $J$ cấp $n$ là các đĩa quanh 0. Với ma trận unita $D = \operatorname{diag}(1, e^{i \varphi}, \dots, e^{i (n - 1) \varphi})$, $D J D^{-1} = e^{-i \varphi} J$, nên $\sigma_{\min}(z I - J)$ chỉ phụ thuộc vào $\lvert z \rvert$. Nhiễu ở góc của @eq:ept-corner cho thấy bán kính ít nhất là $\varepsilon^{1/n}$.

Trong @fig:ept-pseudospectra-jordan, mỗi bán kính lớn hơn một chút so với $\varepsilon^{1/16}$, tức là $0.750$, $0.562$, $0.422$ và $0.316$. Với $\varepsilon = 10^{-16}$, bán kính là $0.10006$. Đây là đĩa của @sec:ept-opening: một thuật toán ổn định ngược có thể trả về bất kỳ điểm nào của nó.

::: figure fig:ept-pseudospectra-jordan {fig=c3-ept-pseudospectra-jordan width=0.75}
Biên của $\Lambda_\varepsilon(J)$ với khối Jordan cấp 16 và $\varepsilon = 10^{-2}$, $10^{-4}$, $10^{-6}$ và $10^{-8}$, từ ngoài vào trong, là các đường tròn bán kính $0.799$, $0.577$, $0.427$ và $0.318$. Chúng được tìm bằng phương pháp chia đôi và được kiểm tra với các đường mức trên một lưới $61 \times 61$ điểm. Đường tròn chấm chấm bán kính $0.1$ là biên với $\varepsilon = 10^{-16}$.
:::

Ma trận Grcar $G$ cấp $N$ có $-1$ ở dưới đường chéo, và 1 trên đường chéo và trên ba đường chéo phía trên nó. Với $N = 32$, các trị riêng của nó có phần thực trong $[0.08, 1.66]$ và phần ảo có môđun tới $2.25$.

Trong @fig:ept-pseudospectra-grcar, tập với $\varepsilon = 10^{-1}$ vươn tới $2.9$ dọc trục ảo, cao hơn hẳn các trị riêng, nhưng không chứa 0, vì $\sigma_{\min}(G) = 0.95$. Tập với $\varepsilon = 10^{-5}$ vẫn có những điểm cách mọi trị riêng $0.11$, gấp $10^{4}$ lần $\varepsilon$. Khi $N$ tăng, các trị riêng di chuyển lung tung trong khi các giả phổ ổn định dần về một miền cố định [@trefethen2005].

::: figure fig:ept-pseudospectra-grcar {fig=c3-ept-pseudospectra-grcar width=0.9}
Biên của $\Lambda_\varepsilon(G)$ với ma trận Grcar cấp 32 và $\varepsilon = 10^{-1}$, $10^{-3}$ và $10^{-5}$, tính từ một lưới $81 \times 71$ điểm, lấy đối xứng qua trục thực vì $G$ thực. Các chấm đen là các trị riêng.
:::

## Tính trên một lưới

Định nghĩa thứ hai gợi ý vẽ các đường mức của $\sigma_{\min}(z I - A)$ trên một lưới. Một SVD đầy đủ tại mỗi điểm tốn $O(n^{3})$ flop. Nếu $A = Q T Q^{*}$ là một dạng Schur thì $z I - A$ có cùng các giá trị kỳ dị với ma trận tam giác $z I - T$. Phép lặp nghịch đảo trên $(z I - T)^{*} (z I - T)$ tốn $O(n^{2})$ flop mỗi bước.

::: algorithm alg:ept-pseudospectra-grid (Giả phổ trên một lưới)
1. tính một dạng Schur phức $A = Q T Q^{*}$
2. với mỗi điểm lưới $z$:
3. | $v \leftarrow$ một vectơ xuất phát đơn vị
4. | lặp cho tới khi ước lượng ổn định:
5. | | giải $(z I - T)^{*} w = v$ (tam giác dưới) và $(z I - T) u = w$ (tam giác trên)
6. | | $s \leftarrow \lVert u \rVert$, $v \leftarrow u / s$
7. | $\sigma_{\min}(z I - A) \leftarrow 1 / \sqrt{s}$
8. vẽ các đường mức của $\log_{10} \sigma_{\min}$ tại các mức $\log_{10} \varepsilon$
:::

`Schur` trong `examples/C3/pspec/` tính $T$ bằng thuật toán QR có dịch chuyển của C1, `SigmaMin` thực hiện các dòng 3 tới 7, và `Grid` chạy trên một lưới. Các phép thử kiểm tra bán kính với $\varepsilon = 10^{-8}$ và rằng $\sigma_{\min}(z I - J)$ chỉ phụ thuộc vào $\lvert z \rvert$.

Đừng cân bằng $A$ trước. Phép cân bằng là một phép đồng dạng đường chéo không unita, và nó làm thay đổi các giả phổ.

::: check chk:ept-pseudospectra
1. Mô tả $\Lambda_\varepsilon(A)$ với $A = \operatorname{diag}(0, 1)$ và $\varepsilon = 0.6$.
2. Tìm một ma trận $E$ có chuẩn $10^{-16}$ làm $0.1$ thành một trị riêng của $J_{16} + E$.
3. Vì sao một phép đồng dạng unita không làm thay đổi các giả phổ?
:::
