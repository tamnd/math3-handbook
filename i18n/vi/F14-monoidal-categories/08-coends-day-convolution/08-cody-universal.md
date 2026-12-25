---
title: Tính chất phổ dụng của tích chập Day
source: content/F14-monoidal-categories/08-coends-day-convolution/08-cody-universal.md
source_hash: "37df7fb5"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính được xác định bởi ảnh của một cơ sở. Nếu một hàm tử trên các tiền bó bảo toàn các đối giới hạn, thì nó được xác định bởi các giá trị của nó trên các tiền bó biểu diễn được. Điều này có đúng cho các hàm tử monoidal không?

## Tiền bó

Cho $\mathcal{A}$ là một phạm trù monoidal nhỏ. Áp dụng @thm:cody-day cho phạm trù monoidal $\mathcal{A}^{\mathrm{op}}$. Ta được một tích trên các tiền bó,
$$ (V * W)(c) = \int^{a, b} \mathcal{A}(c, a \otimes b) \times V(a) \times W(b) , $$ {#eq:cody-day-presheaf}
và phép nhúng Yoneda $\mathsf{y} \colon \mathcal{A} \to [\mathcal{A}^{\mathrm{op}}, \mathsf{Set}]$ là một hàm tử monoidal với $\mathsf{y}(a) * \mathsf{y}(b) \cong \mathsf{y}(a \otimes b)$, $u * v \mapsto u \otimes v$. Với $x \in V(a)$ và $y \in W(b)$, phần tử $x * y$ nằm trong $(V * W)(a \otimes b)$, và các cấu xạ tác động từ bên phải. Các công thức của định lý trở thành
$$ \alpha((x * y) * z) = (x * (y * z)) \, \alpha_{a, b, c} , \qquad \lambda(1_I * x) = x \lambda_a , \qquad \rho(x * 1_I) = x \rho_a . $$ {#eq:cody-presheaf-structure}

Lấy ví dụ $\mathcal{A} = \mathbb{N}$, và cho $X$ là một vật của một phạm trù monoidal $\mathcal{E}$ có các đối tích được $\otimes$ bảo toàn. Hàm tử $n \mapsto X^{\otimes n}$ là monoidal: các ánh xạ cấu trúc của nó là các cấu xạ hình thức, nên các biểu đồ cho chúng giao hoán (@cor:mlch-diagrams). Nó mở rộng lên các dãy tập hợp bằng
$$ \widehat{F}(W) = \coprod_{n} W_n \cdot X^{\otimes n} , $$ {#eq:cody-power-series}
một chuỗi lũy thừa theo $X$ với các hệ số là các tập hợp. Theo @eq:cody-cauchy-product, $\widehat{F}(V) \otimes \widehat{F}(W) \cong \widehat{F}(V * W)$.

## Định lý

::: theorem thm:cody-day-universal (Tính chất phổ dụng của tích chập Day)
Cho $\mathcal{A}$ là một phạm trù monoidal nhỏ. Cho $\mathcal{E}$ là một phạm trù monoidal nhỏ địa phương và đối đầy đủ, trong đó $\otimes$ bảo toàn các đối giới hạn theo mỗi biến.

1. Cho $(F, \varphi, \varphi_0) \colon \mathcal{A} \to \mathcal{E}$ là một hàm tử monoidal. Khi đó $\widehat{F} = - \otimes_{\mathcal{A}} F$ là một hàm tử monoidal $[\mathcal{A}^{\mathrm{op}}, \mathsf{Set}] \to \mathcal{E}$ bảo toàn các đối giới hạn, và có một đẳng cấu monoidal $F \cong \widehat{F} \circ \mathsf{y}$.
2. Phép thu hẹp dọc theo $\mathsf{y}$ là một tương đương từ phạm trù các hàm tử monoidal $[\mathcal{A}^{\mathrm{op}}, \mathsf{Set}] \to \mathcal{E}$ bảo toàn các đối giới hạn tới phạm trù các hàm tử monoidal $\mathcal{A} \to \mathcal{E}$. Các cấu xạ trong cả hai phạm trù là các phép biến đổi monoidal.
:::

::: proof
*Ký hiệu.* Với $x \in V(a)$, cho $j_x \colon F(a) \to \widehat{F}(V) = \int^a V(a) \cdot F(a)$ là ánh xạ cấu trúc của đối mút. Điều kiện đối nêm nói rằng $j_{x f} = j_x F(f)$ với $f \colon a' \to a$. Với $t \colon V \to V'$ ta có $\widehat{F}(t) j_x = j_{t(x)}$. Các ánh xạ đi ra từ $\widehat{F}(V)$ được kiểm tra trên các $j_x$. Hàm tử $\widehat{F}$ bảo toàn các đối giới hạn theo @prop:cody-tensor-hom.

*Các ánh xạ cấu trúc.* Vì $\otimes$ bảo toàn các đối giới hạn theo mỗi biến, $\widehat{F}(V) \otimes \widehat{F}(W)$ là đối mút của $(V(a) \times W(b)) \cdot (F(a) \otimes F(b))$, với các ánh xạ cấu trúc $j_x \otimes j_y$. Ở phía kia, theo @thm:cody-fubini và @thm:cody-co-yoneda,
$$ \begin{aligned} \widehat{F}(V * W) &= \int^c \Bigl( \int^{a, b} \mathcal{A}(c, a \otimes b) \times V(a) \times W(b) \Bigr) \cdot F(c) \\ &\cong \int^{a, b} (V(a) \times W(b)) \cdot \int^c \mathcal{A}(c, a \otimes b) \cdot F(c) \\ &\cong \int^{a, b} (V(a) \times W(b)) \cdot F(a \otimes b) . \end{aligned} $$
Dòng thứ hai dùng việc $S \cdot -$ và $- \cdot F(c)$ bảo toàn các đối mút. Với hàm tử thứ nhất, đây là quy tắc 3 của @sec:cody-co-yoneda, và hàm tử thứ hai là liên hợp trái của $\mathcal{E}(F(c), -)$ theo @eq:cody-copower. Các ánh xạ cấu trúc của đối mút này là $j_{x * y} \colon F(a \otimes b) \to \widehat{F}(V * W)$. Vậy các đẳng cấu $\varphi_{a, b}$ cho một đẳng cấu $\widehat\varphi \colon \widehat{F}(V) \otimes \widehat{F}(W) \to \widehat{F}(V * W)$ với
$$ \widehat\varphi \, (j_x \otimes j_y) = j_{x * y} \, \varphi_{a, b} . $$ {#eq:cody-hat-phi}
Nó là tự nhiên theo $V$ và $W$. Đặt $\widehat\varphi_0 = j_{1_I} \varphi_0 \colon I \to F(I) \to \widehat{F}(\mathsf{y}(I))$. Ánh xạ $j_{1_a} \colon F(a) \to \widehat{F}(\mathsf{y}(a))$ là một đẳng cấu với mỗi $a$, theo @ex:cody-tensors.

*Các tiên đề.* Hợp thành cả hai vế của @eq:mnct-lax-assoc với $(j_x \otimes j_y) \otimes j_z$. Theo @eq:cody-hat-phi và @eq:cody-presheaf-structure,
$$ \begin{aligned} \widehat{F}(\alpha) \, \widehat\varphi \, (\widehat\varphi \otimes 1) ((j_x \otimes j_y) \otimes j_z) &= \widehat{F}(\alpha) \, j_{(x * y) * z} \, \varphi (\varphi \otimes 1) = j_{x * (y * z)} \, F(\alpha) \varphi (\varphi \otimes 1) , \\ \widehat\varphi \, (1 \otimes \widehat\varphi) \, \alpha \, ((j_x \otimes j_y) \otimes j_z) &= \widehat\varphi \, (j_x \otimes j_{y * z}) (1 \otimes \varphi) \, \alpha = j_{x * (y * z)} \, \varphi (1 \otimes \varphi) \alpha . \end{aligned} $$
Hai kết quả bằng nhau, vì $F$ là monoidal. Với đơn vị trái,
$$ \widehat{F}(\lambda) \, \widehat\varphi \, (\widehat\varphi_0 \otimes j_x) = \widehat{F}(\lambda) \, j_{1_I * x} \, \varphi (\varphi_0 \otimes 1) = j_x \, F(\lambda_a) \varphi (\varphi_0 \otimes 1) = j_x \lambda_{F(a)} = \lambda \, (1 \otimes j_x) . $$
Với đơn vị ở bên phải, lập luận là tương tự. Vậy $\widehat{F}$ là một hàm tử monoidal.

*Đẳng cấu.* Đặt $\kappa_a = j_{1_a} \colon F(a) \to \widehat{F}(\mathsf{y}(a))$. Nó là tự nhiên, vì $\widehat{F}(\mathsf{y}(f)) j_{1_a} = j_f = j_{1_b} F(f)$ với $f \colon a \to b$. Ánh xạ $\mathsf{y}(a) * \mathsf{y}(b) \to \mathsf{y}(a \otimes b)$ gửi $1_a * 1_b$ tới $1_{a \otimes b}$. Vậy @eq:cody-hat-phi với $x = 1_a$ và $y = 1_b$ nói rằng $\kappa$ tương thích với các ánh xạ cấu trúc, và điều kiện đơn vị là định nghĩa của $\widehat\varphi_0$. Điều này chứng minh phần 1. Nó cũng cho thấy hàm tử trong phần 2 là toàn ánh cốt yếu.

*Đầy đủ và trung thành.* Cho $L$ và $M$ là các hàm tử monoidal trên $[\mathcal{A}^{\mathrm{op}}, \mathsf{Set}]$ bảo toàn các đối giới hạn, và $\tau \colon L \mathsf{y} \to M \mathsf{y}$ là một phép biến đổi monoidal. Với $x \in V(a)$, cho $\hat x \colon \mathsf{y}(a) \to V$ là ánh xạ với $\hat x(1_a) = x$. Theo @thm:kan-density, $V$ là đối giới hạn của các tiền bó $\mathsf{y}(a)$ trên các phần tử $x$, với các ánh xạ $\hat x$. Hàm tử $L$ bảo toàn đối giới hạn này. Vậy có đúng một ánh xạ $\bar\tau_V \colon L(V) \to M(V)$ sao cho $\bar\tau_V L(\hat x) = M(\hat x) \tau_a$ với mọi $x$. Các ánh xạ $\bar\tau_V$ là tự nhiên theo $V$, mở rộng $\tau$, và là cách chọn duy nhất.

Ta chứng minh rằng $\bar\tau$ là monoidal. Xét hai ánh xạ $L(V) \otimes L(W) \to M(V * W)$ trong @eq:mnct-transformation. Các ánh xạ $L(\hat x) \otimes L(\hat y)$ là các ánh xạ cấu trúc của một đối giới hạn, vì $\otimes$ và $L$ bảo toàn các đối giới hạn. Vậy chỉ cần so sánh sau khi hợp thành với các ánh xạ này. Theo tính tự nhiên, ta quy về trường hợp $V = \mathsf{y}(a)$, $W = \mathsf{y}(b)$. Ở đó $\mathsf{y}(a) * \mathsf{y}(b) \cong \mathsf{y}(a \otimes b)$, và $\tau$ là monoidal. Đơn vị là $\mathsf{y}(I)$, nên điều kiện đơn vị cho $\bar\tau$ chính là điều kiện đơn vị cho $\tau$.
:::

Năm 1970, Brian Day tìm ra tích chập này [@day1970]. Tính chất phổ dụng là của Im và Kelly [@imkelly1986].

::: example ex:cody-free-monoid (Vị nhóm tự do)
Trong @eq:cody-power-series cho $W = E$ là dãy $(1, 1, 1, \ldots)$. Nó là một vị nhóm đối với $*$: mỗi tích $E_i \times E_j \to E_{i + j}$ là ánh xạ duy nhất tới một tập có một phần tử. Một hàm tử monoidal gửi các vị nhóm tới các vị nhóm, nên $\widehat{F}(E) = \coprod_n X^{\otimes n}$ là một vị nhóm trong $\mathcal{E}$. Phép nhân nối $X^{\otimes i} \otimes X^{\otimes j}$ thành $X^{\otimes (i + j)}$. Với $\mathcal{E} = \mathsf{Set}$, nó là vị nhóm các từ trên bảng chữ cái $X$, và với $\mathcal{E} = \mathsf{Vect}_K$, nó là đại số tensor của $X$.
:::

::: check chk:cody-universal
1. Cho $\mathcal{E} = \mathsf{Set}$, và cho $X$ có $3$ phần tử. Phần bậc $4$ của $\widehat{F}(E)$ có bao nhiêu phần tử?
2. Chỗ nào trong chứng minh dùng việc $\otimes$ bảo toàn các đối giới hạn theo mỗi biến?
3. Cho $L$ là một hàm tử monoidal lỏng trên các tiền bó và bảo toàn các đối giới hạn, và cho $L \circ \mathsf{y}$ là monoidal mạnh. Chứng minh rằng $L$ là monoidal mạnh.
:::
