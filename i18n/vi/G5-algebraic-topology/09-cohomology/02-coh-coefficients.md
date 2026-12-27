---
title: "Tích tensor và hệ số"
source: content/G5-algebraic-topology/09-cohomology/02-coh-coefficients.md
source_hash: "7f6e5587"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa tích tensor của các nhóm abel và đồng điều với hệ số, và tính $H_n(\mathbb{R}P^2; \mathbb{Z}/2)$.

## Tích tensor của các nhóm abel

Như trong A2 (@def:tp-bilinear), một ánh xạ $\beta \colon A \times B \to C$ giữa các nhóm abel là *song tuyến tính* nếu nó là một đồng cấu theo mỗi biến khi biến kia cố định.

::: definition def:coh-tensor (Tích tensor của các nhóm abel)
Cho $A$ và $B$ là các nhóm abel. Cho $F$ là nhóm abel tự do với các cặp $(a, b) \in A \times B$ làm cơ sở, và cho $R \subseteq F$ là nhóm con sinh bởi các phần tử
$$ (a + a', b) - (a, b) - (a', b) , \qquad (a, b + b') - (a, b) - (a, b') . $$
Tích tensor của $A$ và $B$ là $A \otimes B = F / R$. Lớp của $(a, b)$ được viết là $a \otimes b$.
:::

::: lean def:coh-tensor
:::

Đây là **tích tensor của các nhóm abel**. Nó là cách dựng của A2 (@def:tp-tensor-product) với $\mathbb{Z}$ thay cho trường. Ánh xạ $(a, b) \mapsto a \otimes b$ là song tuyến tính, theo cách chọn $R$. Mỗi phần tử của $A \otimes B$ là một tổng hữu hạn $\sum_i a_i \otimes b_i$, và $(n a) \otimes b = n (a \otimes b) = a \otimes (n b)$ với mọi số nguyên $n$. Nói riêng $0 \otimes b = a \otimes 0 = 0$.

Như trong A2 (@thm:tp-universal), với mỗi ánh xạ song tuyến tính $\beta \colon A \times B \to C$ có đúng một đồng cấu $\bar{\beta} \colon A \otimes B \to C$ với $\bar{\beta}(a \otimes b) = \beta(a, b)$. Với các đồng cấu $f \colon A \to A'$ và $g \colon B \to B'$, điều này cho ánh xạ $f \otimes g \colon A \otimes B \to A' \otimes B'$ với $a \otimes b \mapsto f(a) \otimes g(b)$.

::: lemma lem:coh-tensor-rules (Các quy tắc cho tích tensor)
Cho $A$, $A'$ và $B$ là các nhóm abel và $n \ge 1$.

1. $\mathbb{Z} \otimes B \cong B$, qua $k \otimes b \mapsto k b$.
2. $(A \oplus A') \otimes B \cong (A \otimes B) \oplus (A' \otimes B)$, và điều tương tự đúng cho tổng trực tiếp của một họ nhóm bất kỳ.
3. $\mathbb{Z}/n \otimes B \cong B / n B$, qua $[k] \otimes b \mapsto k b + n B$.
4. $A \otimes B \cong B \otimes A$, qua $a \otimes b \mapsto b \otimes a$.
:::

::: proof
1. Ánh xạ $(k, b) \mapsto k b$ là song tuyến tính, nên nó cho $\mu \colon \mathbb{Z} \otimes B \to B$. Ánh xạ $b \mapsto 1 \otimes b$ là một đồng cấu $B \to \mathbb{Z} \otimes B$. Hai hợp thành đều là ánh xạ đồng nhất: $\mu(1 \otimes b) = b$, và $k \otimes b = 1 \otimes k b$ với mỗi phần tử sinh.
2. Ánh xạ song tuyến tính $((a, a'), b) \mapsto (a \otimes b, a' \otimes b)$ cho một ánh xạ tới vế phải. Các ánh xạ $A \otimes B \to (A \oplus A') \otimes B$ và $A' \otimes B \to (A \oplus A') \otimes B$ cảm sinh bởi các phép nhúng cho một ánh xạ theo chiều ngược lại. Cả hai hợp thành đều giữ nguyên các phần tử sinh. Với một họ $(A_i)$, một phần tử của $\bigoplus_i A_i$ chỉ có hữu hạn thành phần khác không, và cùng chứng minh đó vẫn đúng.
3. Ánh xạ $([k], b) \mapsto k b + n B$ được định nghĩa tốt, vì $k$ và $k + n$ cho các giá trị sai khác $n b \in n B$. Nó song tuyến tính, nên nó cho một ánh xạ $\mathbb{Z}/n \otimes B \to B / n B$. Ánh xạ $b \mapsto [1] \otimes b$ triệt tiêu $n B$, vì $[1] \otimes n b = [n] \otimes b = 0$. Vậy nó cho một ánh xạ theo chiều ngược lại, và cả hai hợp thành đều giữ nguyên các phần tử sinh.
4. Ánh xạ $(a, b) \mapsto b \otimes a$ là song tuyến tính, và ánh xạ ngược của nó cũng vậy.
:::

::: lean lem:coh-tensor-rules
:::

Vậy tích tensor của hai nhóm abel hữu hạn sinh suy ra được từ các nhân tử cyclic của chúng (@thm:fab-structure). Theo quy tắc 3, $\mathbb{Z}/m \otimes \mathbb{Z}/n \cong (\mathbb{Z}/n) / m (\mathbb{Z}/n) \cong \mathbb{Z}/d$ với $d = \gcd(m, n)$. Ngoài ra $\mathbb{Q} \otimes \mathbb{Z}/n = 0$, vì $\mathbb{Q} = n \mathbb{Q}$, và $\mathbb{Z}^m \otimes \mathbb{Z}^k \cong \mathbb{Z}^{m k}$ theo các quy tắc 1 và 2.

Tích tensor không giữ tính đơn ánh. Phép nhân với $2$ trên $\mathbb{Z}$ là đơn ánh, nhưng khi tensor với $\mathbb{Z}/2$ nó trở thành phép nhân với $2$ trên $\mathbb{Z}/2$, tức ánh xạ không. Nó giữ nửa còn lại của tính khớp.

::: lemma lem:coh-right-exact (Tích tensor là khớp phải)
Cho $A' \xrightarrow{i} A \xrightarrow{j} A'' \to 0$ là khớp, và cho $B$ là một nhóm abel. Khi đó $A' \otimes B \xrightarrow{i \otimes 1} A \otimes B \xrightarrow{j \otimes 1} A'' \otimes B \to 0$ là khớp. Nếu $0 \to A' \to A \to A'' \to 0$ là khớp chẻ ra, thì dãy $0 \to A' \otimes B \to A \otimes B \to A'' \otimes B \to 0$ cũng vậy.
:::

::: proof
Ánh xạ $j \otimes 1$ là toàn ánh, vì $a'' \otimes b = j(a) \otimes b$ khi $j(a) = a''$. Ngoài ra $(j \otimes 1)(i \otimes 1) = j i \otimes 1 = 0$. Cho $Q$ là thương của $A \otimes B$ theo ảnh của $i \otimes 1$, để $j \otimes 1$ cảm sinh một ánh xạ $\bar{j} \colon Q \to A'' \otimes B$. Ta dựng một nghịch đảo của $\bar{j}$. Với $a'' \in A''$ và $b \in B$, chọn $a$ với $j(a) = a''$, và gửi $(a'', b)$ tới lớp của $a \otimes b$ trong $Q$. Một cách chọn khác là $a + i(a')$, làm $a \otimes b$ thay đổi một lượng $i(a') \otimes b$, một phần tử của ảnh. Vậy ánh xạ được định nghĩa tốt, và nó song tuyến tính. Đồng cấu mà nó cảm sinh là nghịch đảo của $\bar{j}$ trên các phần tử sinh. Vậy $\bar{j}$ là một đẳng cấu, và hạt nhân của $j \otimes 1$ là ảnh của $i \otimes 1$.

Với một dãy chẻ ra, $A \cong A' \oplus A''$ với $i$ và $j$ là phép nhúng và phép chiếu, và quy tắc 2 của @lem:coh-tensor-rules cho khẳng định.
:::

::: lean lem:coh-right-exact
:::

## Đồng điều với hệ số

Cho $C$ là một phức xích và $G$ là một nhóm abel. Các nhóm $C_n \otimes G$ với các ánh xạ $\partial \otimes 1$ tạo thành một phức xích $C \otimes G$, vì $(\partial \otimes 1)(\partial \otimes 1) = \partial \partial \otimes 1 = 0$. Đồng điều của nó là **đồng điều với hệ số** trong $G$, viết là $H_n(C; G)$. Với một không gian $X$ ta viết $C_n(X; G) = C_n(X) \otimes G$ và
$$ H_n(X; G) = H_n(C(X) \otimes G) , \qquad H_n(X, A; G) = H_n(C(X, A) \otimes G) . $$ {#eq:coh-coefficients}
Vì $C_n(X)$ là tự do trên các đơn hình kỳ dị, các quy tắc 1 và 2 của @lem:coh-tensor-rules đồng nhất $C_n(X; G)$ với các tổng hữu hạn $\sum_i g_i \sigma_i$ của các đơn hình kỳ dị với hệ số trong $G$. Biên là $\partial (g \sigma) = g \, \partial \sigma$, với $\partial \sigma$ như trong @eq:shom-singular-boundary. Một ánh xạ $f \colon X \to Y$ cho ánh xạ xích $f_\sharp \otimes 1$ và ánh xạ $f_*$ trên $H_n(X; G)$.

Các kết quả của Chương 6 và 7 vẫn đúng với hệ số, với cùng các chứng minh: một đồng luân xích $s$ cho $s \otimes 1$, và các dãy xích chẻ ra vẫn khớp sau phép $\otimes G$ (@lem:coh-right-exact).

Trên $\mathbb{Z}/2$ một xích là một tập hữu hạn các đơn hình, và biên của nó là tập các mặt xuất hiện một số lẻ lần.

## Mặt phẳng xạ ảnh modulo hai

Lấy phức Delta của $\mathbb{R}P^2$ trong Mục 6.3 (@prop:shom-rp2). Nó có hai đỉnh $v$ và $w$, ba cạnh $a$, $b$, $c$ và hai tam giác $\sigma$ và $\tau$, với
$$ \partial \sigma = b - a + c , \quad \partial \tau = a - b + c , \quad \partial a = \partial b = w - v , \quad \partial c = 0 . $$ {#eq:coh-rp2-boundary}

::: proposition prop:coh-rp2 (Mặt phẳng xạ ảnh với hệ số trong $\mathbb{Z}/2$) {lean="none: phát biểu dùng đồng điều đơn hình với hệ số, mà thư viện này chưa định nghĩa"}
Với phức Delta này, $H^\Delta_n(\mathbb{R}P^2; \mathbb{Z}/2) \cong \mathbb{Z}/2$ với $n = 0, 1, 2$, và các nhóm bằng $0$ với $n \ge 3$. Lớp ở bậc $2$ là lớp của $\sigma + \tau$.
:::

::: proof
Modulo $2$ các biên là $\partial \sigma = \partial \tau = a + b + c$, $\partial a = \partial b = v + w$ và $\partial c = 0$. Ở bậc $2$ các chu trình là $0$ và $\sigma + \tau$, nên $H_2 \cong \mathbb{Z}/2$. Ở bậc $1$ các chu trình $x a + y b + z c$ là những chu trình với $x + y = 0$ trong $\mathbb{Z}/2$. Chúng tạo thành một không gian số chiều $2$ trên $\mathbb{Z}/2$, với cơ sở $a + b$ và $c$. Các biên tạo thành đường thẳng sinh bởi $a + b + c$. Vậy $H_1$ có số chiều $2 - 1 = 1$, và lớp của $c$ sinh ra nó. Ở bậc $0$ các biên được sinh bởi $v + w$, nên $H_0 \cong (\mathbb{Z}/2)^2 / \langle v + w \rangle \cong \mathbb{Z}/2$.
:::

Các nhóm nguyên $H_n(\mathbb{R}P^2) \cong \mathbb{Z}, \mathbb{Z}/2, 0$ khi tensor với $\mathbb{Z}/2$ cho $\mathbb{Z}/2, \mathbb{Z}/2, 0$. Vậy $H_2(\mathbb{R}P^2; \mathbb{Z}/2)$ không phải là $H_2(\mathbb{R}P^2) \otimes \mathbb{Z}/2$. Lớp mới $\sigma + \tau$ là một chu trình modulo $2$, nhưng biên nguyên của nó là $2 c$. Mục 9.5 đo hiệu ứng này bằng nhóm $\operatorname{Tor}$ của mục tiếp theo.

::: check chk:coh-coefficients
1. Hãy tính $\mathbb{Z}/4 \otimes \mathbb{Z}/6$ và $(\mathbb{Z} \oplus \mathbb{Z}/3) \otimes \mathbb{Z}/6$.
2. Có phải $2 \otimes 1 = 0$ trong $\mathbb{Z} \otimes \mathbb{Z}/2$ không? Có phải $2 \otimes 1 = 0$ trong $2 \mathbb{Z} \otimes \mathbb{Z}/2$ không, trong đó $2 \mathbb{Z} \subseteq \mathbb{Z}$?
3. Hãy tính $H_n(S^1; \mathbb{Z}/2)$ từ phức Delta có một đỉnh và một cạnh.
:::
