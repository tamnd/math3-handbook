---
title: "Một thứ tự tính được"
source: content/F13-proof-theory/12-beyond-predicativity/04-impd-notation.md
source_hash: "172df028"
translator: agent
reviewed_by: ""
---

Hàm $\psi$ cần đến tập mọi số thứ tự đếm được, và không chương trình nào chứa được một số thứ tự không đếm được. Nhưng một chương trình chứa được các *cách dựng*: đó là những biểu thức hữu hạn với các ký hiệu $0$, $\Omega$, $+$, $\omega^{\cdot}$ và $\psi$. Ta cần một dạng chuẩn cho chúng và một cách so sánh hai biểu thức như vậy, như trong @sec:pdic-codes.

## Những biểu thức nào ở dạng chuẩn

Bây giờ có ba loại số hạng: $\Omega$, $\omega^a$ và $\psi(a)$. Một số thứ tự có thể có nhiều cách dựng, vì hai lý do. Thứ nhất, $\Omega$ và mọi giá trị của $\psi$ đều là số epsilon, nên $\omega^{\Omega} = \Omega$ và $\omega^{\psi(a)} = \psi(a)$. Thứ hai, $\psi$ là hằng trên những khoảng dài: $\psi(\varphi_2(0)) = \psi(\Omega)$. Ta chỉ lấy $\psi(a)$ nếu $a \in C(a)$, vì khi đó $a$ là chỗ cuối cùng trước khi $\psi$ tăng. Điều kiện này nói về các số thứ tự. Đối với các biểu thức, nó trở thành một điều kiện về các giá trị của $\psi$ bên trong $a$.

::: definition def:impd-notation (Ký hiệu số thứ tự) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}
*Số hạng*, *ký hiệu số thứ tự* và thứ tự $<$ giữa chúng được định nghĩa cùng nhau, bằng đệ quy theo *kích thước*, tức là số các ký hiệu $\Omega$, $\omega^{\cdot}$ và $\psi$.

1. Một ký hiệu số thứ tự là một tổng hữu hạn các số hạng không tăng. Tổng rỗng là $0$. Với một ký hiệu số thứ tự $a$, gọi $K(a)$ là tập mọi $\psi(b)$ xuất hiện trong $a$ mà không ở bên trong một $\psi$ nào khác.
2. Ký hiệu $\Omega$ là một số hạng. Nếu $a$ là một ký hiệu số thứ tự thì $\omega^a$ là một số hạng, trừ khi $a$ chỉ là một số hạng duy nhất $\Omega$ hoặc $\psi(b)$. Và $\psi(a)$ là một số hạng nếu $b < a$ với mỗi $\psi(b)$ trong $K(a)$.
3. Các tổng được so sánh từ bên trái, từng số hạng một. Nếu mọi số hạng của tổng ngắn hơn đều khớp thì tổng ấy là tổng nhỏ hơn. Đối với các số hạng, $\omega^a < \omega^b$ nếu $a < b$, $\psi(a) < \psi(b)$ nếu $a < b$, và luôn có $\psi(a) < \Omega$. Nếu $e$ là $\Omega$ hoặc $\psi(c)$ thì $\omega^a < e$ nếu $a < e$, và $e < \omega^a$ nếu $e < a$.
:::

Quy tắc cuối cùng so sánh $\omega^a$ với $e = \omega^e$. Ở đây $a$ và $e$ không bao giờ bằng nhau, vì $\omega^e$ không phải là một số hạng. Mỗi quy tắc dẫn đến hai biểu thức có tổng số ký hiệu ít hơn, nên phép so sánh kết thúc. Ta viết $1$ thay cho $\omega^0$, và viết $\Omega \cdot 2$ và $\Omega^2$ thay cho ký hiệu số thứ tự của hai số này, như trong @eq:impd-base-omega.

::: example ex:impd-notation-compare (Hai ký hiệu số thứ tự và một biểu thức không phải là ký hiệu số thứ tự)
*So sánh $\psi(\Omega + \psi(\Omega))$ với $\psi(\Omega \cdot 2)$.* Cả hai đều là ký hiệu số thứ tự. Đối với biểu thức thứ nhất, $K(a) = \{ \psi(\Omega) \}$, và $\Omega < \Omega + \psi(\Omega)$. Ta so sánh các đối số $\Omega + \psi(\Omega)$ và $\Omega + \Omega$. Các số hạng đầu tiên khớp nhau, và sau đó $\psi(\Omega) < \Omega$. Vậy ký hiệu số thứ tự thứ nhất nhỏ hơn. Các giá trị là $\varepsilon_{\kappa + \kappa}$ với $\kappa = \varphi_2(0)$, theo @exr:impd-psi-omega-plus, và $\varphi_2(1)$.

*Biểu thức $\psi(\psi(\Omega))$ không phải là ký hiệu số thứ tự*, vì $\Omega < \psi(\Omega)$ là sai. Xét như một số thứ tự, nó là $\psi(\kappa) = \kappa$, và ký hiệu số thứ tự của số này là $\psi(\Omega)$ (@fig:impd-notation).
:::

::: figure fig:impd-notation {fig=f13-impd-notation width=0.95}
Ba biểu thức dưới dạng cây: $\psi(\Omega + \psi(\Omega))$, $\psi(\Omega \cdot 2)$ và $\psi(\psi(\Omega))$. Mỗi nút là một ký hiệu, và các số hạng của một tổng đứng cạnh nhau ở bên dưới ký hiệu ấy. Cây thứ ba không phải là ký hiệu số thứ tự: $\psi$ bên trong có một đối số không nhỏ hơn đối số của $\psi$ bên ngoài.
:::

## Định lý

Mỗi ký hiệu số thứ tự có một *giá trị*: hãy đọc các ký hiệu của nó như các số thứ tự và các phép toán.

::: theorem thm:impd-notation (Ký hiệu số thứ tự cho các số thứ tự dựng được) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}

1. Với các ký hiệu số thứ tự $a$ và $b$, $a < b$ đúng khi và chỉ khi giá trị của $a$ nhỏ hơn giá trị của $b$. Vậy các ký hiệu số thứ tự khác nhau có giá trị khác nhau.
2. Giá trị của các ký hiệu số thứ tự là đúng các phần tử của $C(\varepsilon_{\Omega + 1})$.
3. Giá trị của các ký hiệu số thứ tự dưới $\Omega$ là đúng các số thứ tự dưới $\psi(\varepsilon_{\Omega + 1})$.
4. Với các số là mã của biểu thức, “$x$ là một ký hiệu số thứ tự” và “$x < y$” là đệ quy nguyên thủy.
:::

::: proof
Chứng minh nằm trong lý thuyết tập hợp. Ta cũng viết $a$ cho giá trị của $a$. Mọi giá trị đều nhỏ hơn $\varepsilon_{\Omega + 1}$, vì các giá trị của $\psi$ đếm được.

*Bước 1: điều kiện của dạng chuẩn.* Ta viết $|a|$ cho kích thước của $a$. Cho $a$ là một ký hiệu số thứ tự sao cho phần 1 đúng với mọi cặp ký hiệu số thứ tự có kích thước không quá $|a|$. Ta chỉ ra bằng quy nạp theo $|a|$ rằng
$$ a \in C(a) \quad \Longleftrightarrow \quad b < a \text{ với mọi } \psi(b) \text{ trong } K(a) . $$ {#eq:impd-normal-psi}
Giả sử vế phải đúng, và cho $\psi(b) \in K(a)$. Vì $\psi(b)$ là một ký hiệu số thứ tự và $|b| < |a|$, ta có $b \in C(b)$ theo giả thiết quy nạp. Từ $b < a$, ta được $b \in C(a)$ và sau đó $\psi(b) \in C(a)$. Và $a$ được tạo từ $K(a)$, $0$ và $\Omega$ bằng các tổng và các lũy thừa của $\omega$, nên $a \in C(a)$. Bây giờ giả sử $a \in C(a) = D_{\psi(a)}$. Theo phần 1 của @lem:impd-closed, cùng với $a$, tập này chứa các số hạng trong dạng chuẩn của $a$ và các số mũ của chúng. Theo cách này, ta đi đến mỗi $\psi(b)$ trong $K(a)$. Vậy $\psi(b) < \psi(a)$, và do đó $b < a$.

*Bước 2: phần 1.* Ta dùng quy nạp theo số lớn hơn trong hai kích thước, và khi số lớn hơn này như nhau thì quy nạp theo tổng của chúng. Ta chỉ ra rằng các quy tắc trong phần 3 của @def:impd-notation đúng đối với các giá trị. Như vậy là đủ, vì có đúng một trong các khẳng định $a < b$, $a = b$ và $b < a$ đúng đối với các biểu thức, và cũng vậy đối với các số thứ tự.

- *Hai tổng, không phải cả hai đều là một số hạng duy nhất.* Hai số hạng của hai tổng khác nhau có tổng kích thước nhỏ hơn, và hai số hạng của cùng một tổng có kích thước nhỏ hơn. Vậy thứ tự của các số hạng là thứ tự của các giá trị của chúng, và ta áp dụng được @prop:oar-normal-compare.
- *Hai số hạng $\omega^a$ và $\omega^b$.* Đối với $a$ và $b$, cả hai kích thước đều nhỏ hơn.
- *Hai số hạng $\omega^a$ và $e = \omega^e$.* Đối với $a$ và $e$, số lớn hơn trong hai kích thước không tăng, còn tổng của chúng giảm.
- *Hai số hạng $\psi(a)$ và $\psi(b)$ với $a < b$.* Đối với $a$ và $b$, và đối với mọi cặp ở bước 1 cho $a$, số lớn hơn trong hai kích thước đều giảm. Vậy $a \in C(a) \subseteq C(b)$, và $\psi(a) < \psi(b)$. Và luôn có $\psi(a) < \Omega$.

*Bước 3: phần 2.* Gọi $N$ là tập mọi giá trị. Nếu $\psi(a)$ là một ký hiệu số thứ tự thì $a < \varepsilon_{\Omega + 1}$. Vậy, bằng quy nạp theo kích thước, $N \subseteq C(\varepsilon_{\Omega + 1})$. Để có chiều kia, ta chỉ ra $C(\alpha) \subseteq N$ bằng quy nạp theo $\alpha \le \varepsilon_{\Omega + 1}$. Chỉ cần chỉ ra rằng $N \cap C(\alpha)$ có ba tính chất của $C(\alpha)$ trong @def:impd-psi. Hai tính chất đầu là rõ ràng: trong một tổng, các số hạng đứng trước một số hạng lớn hơn biến mất, và $\omega^e = e$. Với tính chất thứ ba, cho $\xi < \alpha$ thuộc $N \cap C(\alpha)$. Tập $C(\xi)$ có những phần tử lớn hơn $\xi$, vì $\Omega$, $\omega^{\Omega + 1}$, $\omega^{\omega^{\Omega + 1}}, \dots$ không có cận trên nào dưới $\varepsilon_{\Omega + 1}$. Gọi $\xi'$ là phần tử nhỏ nhất của $C(\xi)$ với $\xi' \ge \xi$. Không có phần tử nào của $C(\xi) = D_{\psi(\xi)}$ lớn hơn hoặc bằng $\xi$ mà nhỏ hơn $\xi'$. Vậy $\psi(\xi)$ cũng thỏa mãn @eq:impd-psi-least cho $\xi'$, và $\psi(\xi') = \psi(\xi)$. Khi đó $C(\xi') = C(\xi)$ chứa $\xi'$. Theo giả thiết quy nạp cho $\xi$, số thứ tự $\xi'$ có một ký hiệu số thứ tự $a$. Theo bước 1, $\psi(a)$ là một ký hiệu số thứ tự, và giá trị của nó là $\psi(\xi)$.

*Bước 4: phần 3 và phần 4.* Theo @lem:impd-closed, các phần tử của $C(\varepsilon_{\Omega + 1})$ dưới $\Omega$ là các số thứ tự dưới $\psi(\varepsilon_{\Omega + 1})$. Định nghĩa là một phép đệ quy theo kích thước, và mọi biểu thức mà nó xét đến đều là những phần của các biểu thức đã cho.
:::

Vậy các số thứ tự dưới [[bachmann-howard-ordinal|số thứ tự Bachmann-Howard]] cũng chính là những xâu hữu hạn nhất định với một thứ tự tính được. Trong định nghĩa của $\psi$, $\Omega$ là một số thứ tự không đếm được. Trong các ký hiệu số thứ tự, nó chỉ là một ký hiệu lớn hơn mọi $\psi(a)$. Một lý thuyết như $\mathsf{ID}_1$ có thể nói về các xâu ấy, và nó không phải biết gì về những thứ không đếm được. Thay cho một chứng minh rằng $\Omega$ là một thứ tự tốt, nó cần một chứng minh rằng phần *dưới* $\Omega$ là một thứ tự tốt. Đó là nhiệm vụ của @sec:impd-lower.

::: check chk:impd-notation

1. Trong các biểu thức sau, những biểu thức nào là ký hiệu số thứ tự: $\omega^{\Omega + 1}$, $\omega^{\psi(0)}$, $\psi(\psi(0))$, $\psi(\psi(\Omega) + 1)$?
2. Số nào lớn hơn, $\psi(\omega^{\Omega + 1})$ hay $\omega^{\psi(\Omega \cdot 2) + 1}$?
3. Việc $\varepsilon_{\Omega + 1}$ là giới hạn của các phần tử của $C(0)$ được dùng ở chỗ nào trong chứng minh?
:::
