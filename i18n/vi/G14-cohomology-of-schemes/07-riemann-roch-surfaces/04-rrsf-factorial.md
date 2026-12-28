---
title: "Vành địa phương chính quy có số chiều 2"
source: content/G14-cohomology-of-schemes/07-riemann-roch-surfaces/04-rrsf-factorial.md
source_hash: "c8a14ce8"
translator: agent
reviewed_by: ""
---

## Mọi đường cong đều có một phương trình địa phương

Cho đến đây ta đã làm việc với các ước Cartier hữu hiệu. Có phải mọi đường cong trên một mặt đều là một ước như thế không? Điều đó đúng nếu mỗi iđêan nguyên tố có độ cao $1$ trong một vành địa phương $\mathcal{O}_{X, P}$ đều là iđêan chính. Đối với một miền nguyên Noether, tính chất này chính là tính phân tích duy nhất (@prop:kpit-ufd).

::: theorem thm:rrsf-factorial (Các vành chính quy có số chiều 2 là phân tích duy nhất) {lean="none: Mathlib không có định lý như vậy cho các vành địa phương chính quy"}
Cho $(A, \mathfrak{m}, \kappa)$ là một vành địa phương chính quy Noether có số chiều nhiều nhất là $2$. Khi đó $A$ là một miền phân tích duy nhất.
:::

::: proof
Vành $A$ là một miền nguyên (@thm:rlr-domain). Khi số chiều là $0$, nó là một trường, và khi số chiều là $1$, nó là một vành định giá rời rạc (@prop:rlr-dimension-one). Giả sử số chiều bằng $2$ và $\mathfrak{m} = (u, v)$. Cho $\mathfrak{p}$ là một iđêan nguyên tố có độ cao $1$. Theo @prop:kpit-ufd, chỉ cần chỉ ra rằng $\mathfrak{p}$ là iđêan chính.

*Một nhóm Tor bằng không.* Dãy $u, v$ là chính quy, vì $A$ và $A/(u)$ là các miền nguyên (@prop:rlr-quotient). Vậy phức Koszul
$$ 0 \to A \xrightarrow{\ (-v, u)\ } A^2 \xrightarrow{\ (u, v)\ } A \to \kappa \to 0 $$
là khớp (@thm:exto-koszul-regular). Ta lấy tích tensor của phức này với $B = A/\mathfrak{p}$ và được
$$ \operatorname{Tor}_2^A(\kappa, B) = \{\, b \in B : ub = vb = 0 \,\} . $$
Vành $B$ là một miền nguyên và không là một trường, vì $\mathfrak{p} \neq \mathfrak{m}$. Vậy $u$ hoặc $v$ khác $0$ trong $B$, và nhóm này bằng $0$. Từ $0 \to \mathfrak{p} \to A \to B \to 0$ ta được dãy khớp $\operatorname{Tor}_2^A(\kappa, B) \to \operatorname{Tor}_1^A(\kappa, \mathfrak{p}) \to \operatorname{Tor}_1^A(\kappa, A) = 0$. Vậy $\operatorname{Tor}_1^A(\kappa, \mathfrak{p}) = 0$.

*Iđêan là tự do.* Đặt $n = \dim_\kappa \mathfrak{p}/\mathfrak{m}\mathfrak{p}$. Theo bổ đề Nakayama (@thm:jrad-nakayama), có một dãy khớp $0 \to N \to A^n \to \mathfrak{p} \to 0$, trong đó $\kappa^n \to \mathfrak{p}/\mathfrak{m}\mathfrak{p}$ là song ánh. Có một toàn ánh từ nhóm $\operatorname{Tor}_1^A(\kappa, \mathfrak{p}) = 0$ lên hạt nhân của ánh xạ $N/\mathfrak{m}N \to \kappa^n$, và ảnh của ánh xạ sau bằng $0$. Vậy $N/\mathfrak{m}N = 0$, và $N = 0$ theo bổ đề Nakayama. Do đó $\mathfrak{p} \cong A^n$. Trên trường các phân thức của $A$, iđêan $\mathfrak{p} \neq 0$ có hạng $1$, nên $n = 1$ và $\mathfrak{p}$ là iđêan chính.
:::

Một vành địa phương chính quy có số chiều bất kỳ là phân tích duy nhất [@stacksproject2026, Tag 0AG0]. Ta chỉ cần trường hợp ở trên.

::: corollary cor:rrsf-divisors (Ước Weil và ước Cartier) {lean="none: Mathlib không có các ước trên các lược đồ"}
Cho $X$ là một mặt.

1. Mỗi đường cong trên $X$ là một ước Cartier hữu hiệu. Mỗi ước hữu hiệu là $\sum_i n_iC_i$ với các đường cong $C_i$ và các số nguyên $n_i \geq 1$, theo một cách duy nhất. Ánh xạ $\operatorname{Pic} X \to \operatorname{Cl} X$ là một đẳng cấu.
2. Cho $x \in X$ là một điểm đóng và $U = X \setminus \{x\}$. Khi đó ánh xạ thu hẹp $\operatorname{Pic} X \to \operatorname{Pic} U$ là một đẳng cấu.
3. Nếu $C$ là một đường cong trên $X$ và $D$ là một ước hữu hiệu không chứa $C$ thì $C \cdot D \geq 0$. Nói riêng, $C^2 \geq 0$ nếu $C \sim D$ với một ước $D$ như vậy.
:::

::: proof
Các vành địa phương của $X$ là chính quy và có số chiều nhiều nhất là $2$, nên $X$ là phân tích duy nhất địa phương. Bây giờ phần 1 là @thm:lbd-factorial, và phần 2 suy ra từ phần 1 và @prop:lbd-open. Phần 3 là @prop:rrsf-local.
:::

Vậy trên một mặt, ta có thể nói về một đường cong và về lớp của nó, và ta dùng các từ “ước” và “ước Weil” cho cùng một khái niệm. Nói riêng, mỗi ước là hiệu của hai ước hữu hiệu, và để biết mọi số $D \cdot D'$ thì chỉ cần biết $D \cdot C$ với mọi đường cong $C$.

::: example ex:rrsf-cone (Nửa điểm)
Giả thiết này là cần thiết. Cho $Q \subset \mathbb{P}^3_k$ là nón $uv = w^2$ và $L$ là đường thẳng $u = w = 0$ trên nón đó. Tại đỉnh, vành địa phương là chuẩn tắc và có số chiều $2$, nhưng iđêan tối đại của nó cần đến ba phần tử sinh $u, v, w$. Iđêan nguyên tố $(u, w)$ của $L$ không là iđêan chính: $\operatorname{div} u = 2L$ (@prop:lbd-cone).

Một thiết diện phẳng $H$ có bậc $2$, nên $H$ và một thiết diện phẳng khác $H'$ gặp nhau tại $2$ điểm. Theo @ex:lbd-projective-cone, $H \sim 2L$. Một phép ghép cặp cộng tính trên mọi ước Weil sẽ cho $4L^2 = 2$, nên $L^2 = \frac{1}{2}$. Hai đường thẳng khác nhau trên nón chỉ gặp nhau tại đỉnh, và ở đỉnh chúng sẽ gặp nhau tại nửa điểm. Không có đặc trưng Euler nào có giá trị này.
:::

::: check chk:rrsf-factorial

1. Cho $A = k[x, y]_{(x, y)}$ và cho $\mathfrak{p}$ là iđêan nguyên tố của đường cong $t \mapsto (t^2, t^3)$. Tìm một phần tử sinh của $\mathfrak{p}$.
2. Chứng minh trên không còn đúng ở bước nào đối với đỉnh của nón $uv = w^2$?
3. Cho $C$ và $D$ là hai đường cong trên một mặt với $C \cdot D < 0$. Từ đó suy ra điều gì?
:::
