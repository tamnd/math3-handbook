---
title: "Một cận cho mọi lược đồ con"
source: content/G14-cohomology-of-schemes/09-hilbert-polynomials/07-hpol-bounded.md
source_hash: "efd73b1d"
translator: agent
reviewed_by: ""
---

## Cận

Cho $P \neq 0$ là đa thức Hilbert của một lược đồ con đóng $X \neq \mathbb{P}^n$ của $\mathbb{P}^n$. Khi đó số Gotzmann là cận tốt nhất cho chỉ số chính quy của mọi lược đồ con của $\mathbb{P}^n$ có đa thức này. Nó là giá trị lớn nhất của chỉ số chính quy của các iđêan đơn thức bão hòa có đa thức $P$ [@haimansturmfels2004, Mục 4]. Một cận lớn hơn thuộc loại này có một chứng minh ngắn, và với nhiều mục đích thì cận nào cũng đủ. Chứng minh của Mumford [@mumford1966] là một phép quy nạp theo các thiết diện siêu phẳng. Với một đa thức $P \in \mathbb{Q}[z]$, ta định nghĩa các số nguyên $m_0(n, P)$ bởi
$$ m_0(0, P) = 0 , \qquad m_0(n, P) = m_1 + \max(P(m_1 - 1), 0) , \quad m_1 = m_0(n - 1, \ P(z) - P(z - 1)) . $$ {#eq:hpol-recursion}
Nếu một giá trị của $P$ trong hệ thức truy hồi này không phải là số nguyên thì ta làm tròn nó lên.

::: theorem thm:hpol-mumford (Mumford) {lean="none: phát biểu dùng đối đồng điều của các bó mạch lạc trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $n \geq 0$ và $P \in \mathbb{Q}[z]$. Với mọi trường $k$ và mọi lược đồ con đóng $X \subseteq \mathbb{P}^n_k$ có $P_X = P$, bó iđêan $\mathcal{I}_X$ là $m_0(n, P)$-chính quy.
:::

::: proof
Kế hoạch có bốn bước. Ta cắt $X$ bằng một siêu phẳng tổng quát $H$ và biết một cận $m_1$ cho $X \cap H$ bằng quy nạp. Điều này cho ta $H^i(\mathcal{I}_X(m)) = 0$ với $i \geq 2$ trong đúng miền cần thiết. Sau đó ta chỉ ra rằng $h^1(\mathcal{I}_X(m))$ giảm nghiêm ngặt theo $m$ cho đến khi bằng $0$. Giá trị ở lúc bắt đầu của sự giảm dần này nhiều nhất là $P(m_1 - 1)$.

Giả sử $n = 0$. Khi đó $\mathcal{I}_X$ là một bó trên một điểm, và nó là $0$-chính quy. Bây giờ giả sử $n \geq 1$. Theo phép đổi cơ sở phẳng (@thm:cech-flat-base-change), các số $h^i(\mathcal{I}_X(m))$ và đa thức không thay đổi nếu ta thay $k$ bằng $k(u)$. Vậy ta có thể giả sử $k$ vô hạn. Viết $\mathcal{I} = \mathcal{I}_X$.

*Siêu phẳng.* Lược đồ $X$ có hữu hạn điểm liên kết (@prop:pdec-ass-finite). Với mỗi điểm liên kết, các dạng tuyến tính triệt tiêu tại đó lập thành một không gian con thực sự của $S_1$. Vì trường vô hạn, có một dạng tuyến tính $h \neq 0$ nằm ngoài hữu hạn không gian con này. Khi đó $h : \mathcal{O}_X(-1) \to \mathcal{O}_X$ là đơn ánh. Đặt $H = V_+(h) \cong \mathbb{P}^{n-1}_k$, và gọi $\mathcal{J} \subseteq \mathcal{O}_H$ là bó iđêan của $X \cap H$. Ba ánh xạ $h$ trên $\mathcal{I}$, $\mathcal{O}_{\mathbb{P}^n}$ và $\mathcal{O}_X$ là đơn ánh, nên các đối hạt nhân của chúng lập thành một dãy khớp, và đối hạt nhân ứng với $\mathcal{I}$ là $\mathcal{J}$. Ta xoắn với $\mathcal{O}(m)$:
$$ 0 \to \mathcal{I}(m - 1) \xrightarrow{h} \mathcal{I}(m) \to \mathcal{J}(m) \to 0 . $$ {#eq:hpol-restriction}
Như trong @eq:hpol-cut, đa thức của $X \cap H$ là $P(z) - P(z - 1)$, vì $h$ là đơn ánh trên $\mathcal{O}_X(-1)$. Theo giả thiết quy nạp, $\mathcal{J}$ là $m_1$-chính quy. Vậy $H^i(\mathcal{J}(m)) = 0$ với $i \geq 1$ và $m \geq m_1 - i$ (@thm:sfin-mumford).

*Các nhóm với $i \geq 2$.* Giả sử $m \geq m_1 - i$. Trong
$$ H^{i-1}(\mathcal{J}(m + 1)) \to H^i(\mathcal{I}(m)) \to H^i(\mathcal{I}(m + 1)) $$
nhóm thứ nhất bằng $0$. Vậy $H^i(\mathcal{I}(m))$ được chứa trong $H^i(\mathcal{I}(m + 1))$, rồi trong $H^i(\mathcal{I}(m + 2))$, và cứ như thế. Các nhóm này bằng $0$ khi số xoắn đủ lớn (@thm:sfin-serre). Do đó
$$ H^i(\mathcal{I}(m)) = 0 \quad \text{với } i \geq 2, \ m \geq m_1 - i . $$ {#eq:hpol-higher-zero}

*Sự giảm dần của $h^1$.* Giả sử $m \geq m_1$. Vì $H^1(\mathcal{J}(m)) = 0$, dãy
$$ H^0(\mathcal{I}(m)) \xrightarrow{\rho_m} H^0(\mathcal{J}(m)) \to H^1(\mathcal{I}(m - 1)) \to H^1(\mathcal{I}(m)) \to 0 $$ {#eq:hpol-descent}
là khớp. Vậy $h^1(\mathcal{I}(m)) \leq h^1(\mathcal{I}(m - 1))$, và có đẳng thức khi và chỉ khi $\rho_m$ là toàn ánh. Giả sử $\rho_m$ là toàn ánh. Bó $\mathcal{J}$ là $m$-chính quy, nên $H^0(\mathcal{J}(m + 1))$ được sinh bởi các tích của các dạng tuyến tính trên $H$ với các phần tử của $H^0(\mathcal{J}(m))$ (@thm:sfin-mumford). Tất cả các tích này nâng được lên $H^0(\mathcal{I}(m + 1))$. Vậy $\rho_{m+1}$ là toàn ánh. Tiếp tục như vậy, ta được
$$ h^1(\mathcal{I}(m - 1)) = h^1(\mathcal{I}(m)) = h^1(\mathcal{I}(m + 1)) = \dots , $$
và các số này bằng $0$ khi số xoắn đủ lớn. Vì vậy, kể từ $m = m_1 - 1$, các số $h^1(\mathcal{I}(m))$ giảm ít nhất $1$ ở mỗi bước cho đến khi bằng $0$. Với $h = h^1(\mathcal{I}(m_1 - 1))$, ta được
$$ H^1(\mathcal{I}(m)) = 0 \quad \text{với } m \geq m_1 - 1 + h . $$

*Lúc bắt đầu.* Ta có $m_1 \geq 0$, nên $m_1 - 1 \geq -1 \geq -n$ và $\chi(\mathcal{O}_{\mathbb{P}^n}(m_1 - 1)) = h^0(\mathcal{O}_{\mathbb{P}^n}(m_1 - 1))$. Theo @eq:hpol-higher-zero, mọi $H^i(\mathcal{I}(m_1 - 1))$ với $i \geq 2$ đều bằng $0$. Vậy
$$ h = h^0(\mathcal{I}(m_1 - 1)) - \chi(\mathcal{I}(m_1 - 1)) = h^0(\mathcal{I}(m_1 - 1)) - h^0(\mathcal{O}_{\mathbb{P}^n}(m_1 - 1)) + P(m_1 - 1) \leq P(m_1 - 1) , $$ {#eq:hpol-start}
vì $\mathcal{I} \subseteq \mathcal{O}_{\mathbb{P}^n}$. Do đó $m_1 + h \leq m_0(n, P)$. Vậy $\mathcal{I}$ là $m_0(n, P)$-chính quy: nhóm $H^1$ bằng $0$ kể từ $m_0(n, P) - 1$, và @eq:hpol-higher-zero cho ta các nhóm còn lại.
:::

::: example ex:hpol-mumford-numbers (Hai loại cận)
*Điểm.* Với đa thức hằng $P = r \geq 0$ và $n \geq 1$, hiệu $P(z) - P(z - 1)$ bằng $0$, nên $m_1 = 0$ và $m_0(n, r) = r$. Đây là cận tốt nhất: $r$ điểm trên một đường thẳng cần đến một dạng bậc $r$.

*Đường cong.* Với $P(z) = dz + 1 - p_a$ và $n \geq 2$, hiệu này là $d$. Vậy $m_1 = d$, và nếu $P(d - 1) \geq 0$ thì
$$ m_0(n, P) = d + d(d - 1) + 1 - p_a = d^2 + 1 - p_a . $$
Với $3z + 1$, số này là $10$, còn số Gotzmann là $4$. Với $4z$, số này là $16$, so với $6$.
:::

Định lý không mở rộng được từ các bó iđêan sang mọi bó mạch lạc.

::: example ex:hpol-unbounded (Không có cận chung cho mọi bó)
Trên $\mathbb{P}^1$, các bó $\mathcal{O}(a) \oplus \mathcal{O}(-a)$, $a \geq 0$, đều có đa thức $(m + a + 1) + (m - a + 1) = 2m + 2$. Nhưng $H^1(\mathcal{O}(m - 1 - a)) = 0$ chỉ khi $m \geq a$. Vậy chỉ số chính quy là $a$, và không có cận nào đúng cho tất cả các bó này. Chứng minh không còn đúng tại @eq:hpol-start, ở đó ta đã dùng việc $\mathcal{I}$ được chứa trong $\mathcal{O}_{\mathbb{P}^n}$.
:::

## Mọi lược đồ con trong một đa tạp Grassmann

Với $n$ và $P$ cố định, bây giờ ta có một bậc $m$ mà ở đó mọi $X$ được mô tả bằng đại số tuyến tính. Đặt $S = k[x_0, \dots, x_n]$.

::: corollary cor:hpol-grassmannian (Các lược đồ con xem như các không gian con) {lean="none: phát biểu dùng đối đồng điều của các bó mạch lạc trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $n \geq 1$, cho $k$ là một trường, và giả sử $m \geq m_0(n, P)$. Với mọi lược đồ con đóng $X \subseteq \mathbb{P}^n_k$ có $P_X = P$, ta có:

1. Không gian $H^0(\mathcal{I}_X(m))$ là một không gian con của $S_m$ có số chiều $\binom{m + n}{n} - P(m)$.
2. Lược đồ $X$ là lược đồ con đóng được xác định bởi các dạng trong $H^0(\mathcal{I}_X(m))$.

Vậy $X \mapsto H^0(\mathcal{I}_X(m))$ là một đơn ánh từ tập các $X$ này đến tập các không gian con của $S_m$ có số chiều đó.
:::

::: proof
Đặt $\mathcal{I} = \mathcal{I}_X$. Bó này là $m$-chính quy, nên $\mathcal{I}(m)$ được sinh bởi các lát cắt toàn cục của nó (@thm:sfin-mumford). Đây là khẳng định 2. Các nhóm $H^i(\mathcal{I}(m))$ bằng $0$ với $i > 0$. Vậy $h^0(\mathcal{I}(m)) = \chi(\mathcal{O}_{\mathbb{P}^n}(m)) - P(m)$. Vì $m \geq 0$, số thứ nhất ở vế phải là $\binom{m + n}{n}$.
:::

::: corollary cor:hpol-finite (Hữu hạn hàm Hilbert) {lean="none: phát biểu dùng đối đồng điều của các bó mạch lạc trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cố định $n$ và $P$. Chỉ có hữu hạn hàm xuất hiện dưới dạng $H_X$ với các lược đồ con đóng $X \subseteq \mathbb{P}^n_k$ có $P_X = P$, trong đó $k$ là một trường bất kỳ. Nếu $k$ hữu hạn thì chỉ có hữu hạn $X$ như vậy.
:::

::: proof
Với $n = 0$, có hai lược đồ con. Giả sử $n \geq 1$. Với $m \geq m_0(n, P)$, ta có $H_X(m) = P(m)$ theo @prop:hpol-agreement. Với hữu hạn $m \geq 0$ nhỏ hơn, ta có $0 \leq H_X(m) \leq \binom{m + n}{n}$. Nếu $k$ hữu hạn thì $S_m$ chỉ có hữu hạn không gian con.
:::

Các không gian con của $S_m$ có cùng một số chiều cho trước là các điểm của một đa tạp Grassmann. Những không gian con nào trong số đó đến từ các lược đồ con có đa thức $P$? Số Gotzmann cho ta các phương trình tường minh cho chúng, và các họ trên một cơ sở $T$ bất kỳ cho ta cùng một bức tranh, theo @thm:hpol-flat và các dạng của định lý này cho $T$ tổng quát. Lược đồ thu được theo cách này là lược đồ Hilbert. Việc xây dựng nó là một chủ đề của G23.

::: check chk:hpol-bounded

1. Tính $m_0(3, 2z + 1)$ từ hệ thức truy hồi. Một đường conic trơn trong một mặt phẳng của $\mathbb{P}^3$ có chỉ số chính quy nào?
2. Chứng minh dùng giả thiết $k$ vô hạn ở chỗ nào, và vì sao đây không phải là một hạn chế?
3. Ở bước nào của chứng minh ta cần $\mathcal{I}_X$ là một bó iđêan?
:::
