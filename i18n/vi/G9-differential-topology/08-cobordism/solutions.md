---
title: "Lời giải"
source: content/G9-differential-topology/08-cobordism/solutions.md
source_hash: "f5b25278"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cobd-opening
1. Một ví dụ là một mặt cầu bỏ đi bốn đĩa mở, và mặt này liên thông. Hai hình trụ là một ví dụ khác, với hai thành phần liên thông. Khâu thêm một cái ống vào mặt thứ nhất, ta được các ví dụ khác nữa.
2. Một đoạn thẳng nối hai trong ba điểm. Một đoạn thẳng thứ hai đi từ điểm thứ ba đến điểm duy nhất kia. Vậy có hai thành phần liên thông, và ta có thể thêm các đường tròn.
3. Biên của nó là một đường tròn, không phải hai. Vậy nó là một cobordism từ $S^1$ đến $\emptyset$, không có định hướng.
:::

::: answer chk:cobd-groups
1. Vi phôi này bảo toàn định hướng nếu ta xem nó là một ánh xạ $M \to -M$. Vậy $[M] = [-M] = -[M]$, và $2[M] = 0$.
2. Với $x = y$ có bậc lẻ $m$, dấu là $(-1)^{m \cdot m} = -1$. Vậy $x^2 = -x^2$, tức là $2x^2 = 0$.
3. Mặt xuyến và chai Klein có lớp $0$. Lớp thứ nhất là $[\mathbb{R}P^2]$. Lớp thứ hai là $5[\mathbb{R}P^2] = [\mathbb{R}P^2]$. Không mặt nào trong hai mặt này là biên.
:::

::: answer chk:cobd-surgery
1. Đó là chai Klein. Cái ống được khâu vào mặt cầu với một đầu bị lật ngược. Kết quả có $\chi = 0$ và không định hướng được.
2. Dùng ba phẫu thuật với $\lambda = 3$, mỗi mặt cầu một phẫu thuật. Cobordism là ba quả cầu. Một cách khác là trước hết nối các mặt cầu bằng hai phẫu thuật với $\lambda = 1$, rồi dùng một phẫu thuật với $\lambda = 3$. Cobordism của cách này là một quả cầu bỏ đi hai quả cầu mở nhỏ hơn.
3. Ở đây $\lambda = 2$ và $m = 4$, nên vế phải là $(-1)^2 (1 + 1) = 2$. Vế trái là $\chi(S^4) - \chi(S^1 \times S^3) = 2 - 0$.
:::

::: answer chk:cobd-framed
1. Một ánh xạ hằng có giá trị $c$ có nghịch ảnh rỗng tại mỗi $y \neq c$, và $y$ là một giá trị chính quy. Vậy tập rỗng ứng với ánh xạ này. Một ví dụ khác là đường tròn $(U, u_0)$, có khung pháp mở rộng được lên một đĩa. Với đường tròn này, $\operatorname{lk}(U, U^+) = 0$.
2. Số này là tổng lấy theo mọi cặp: $\operatorname{lk}(K_1, K_1^+) + \operatorname{lk}(K_2, K_2^+) + 2 \operatorname{lk}(K_1, K_2) = -1 - 1 + 2 = 0$. Vậy $f$ đồng luân với một ánh xạ hằng.
3. Vectơ $\mathbf{x}$ và vectơ tiếp xúc quay một vòng trong mặt phẳng, còn $\mathbf{e}_3$ và $\mathbf{e}_4$ không di chuyển. Vậy $\delta_1 = 1$ và $\delta = 1 + 1 = 0$. Nửa mặt cầu $\{ (t, \mathbf{x}) : t^2 + |\mathbf{x}|^2 = 1 , \ t \geq 0 \}$ trong $[0, 2] \times \mathbb{R}^4$, với $\mathbf{x}$ trong mặt phẳng này, giải thích kết quả đó. Khung pháp của nó là vectơ $(t, \mathbf{x})$ cùng với $\mathbf{e}_3$ và $\mathbf{e}_4$.
:::

::: answer chk:cobd-thom
1. Với phân thớ tầm thường, $D(E)$ là một hình trụ, và cả hai đường tròn biên được biến thành một điểm. Vậy không gian Thom là một mặt cầu với hai điểm được đồng nhất với nhau. Với phân thớ Möbius, $D(E)$ là một dải Möbius có một đường tròn biên, và không gian Thom là $\mathbb{R}P^2$.
2. Có, nếu ta cũng có $N \geq n + k + 1$. Mặt cầu là biên, nên $c_M$ có lớp $0 \in \mathfrak{N}_n$. Ánh xạ hằng $\infty$ là một ánh xạ tốt với nghịch ảnh rỗng, nên nó có cùng lớp đó. Theo song ánh của @thm:cobd-thom, hai ánh xạ này đồng luân với nhau.
3. Điều kiện về $k$ dùng để đặt cobordism $W$ có số chiều $n + 1$ vào số chiều $n + k + 1 \geq 2(n + 1) + 1$. Với riêng $M$, điều kiện $k \geq n + 1$ là đủ. Điều kiện về $N$ được dùng cho các ánh xạ $L_x$: các cặp $(x, u)$ tạo thành một đa tạp có số chiều $n + k$, và số này phải nhỏ hơn $N$.
:::

::: answer chk:cobd-numbers
1. Ta có $\sigma(M) = \sigma(-M) = -\sigma(M)$, nên $\sigma(M) = 0$. Vì $\sigma(\mathbb{C}P^2) = 1$, mặt phẳng $\mathbb{C}P^2$ không có một vi phôi như vậy.
2. Ta có $\sigma = 1 + 1 - 1 = 1$ và $\chi = 3 + 3 + 3 - 2 - 2 = 5$. Mỗi số đều cho thấy rằng đa tạp này không phải là biên có định hướng. Vì $\chi$ lẻ, nó cũng không phải là biên khi bỏ qua định hướng.
3. Trong @eq:cobd-stokes, vì tích phân trên $W$ cần một định hướng. Ví dụ $\mathbb{C}P^2 \sqcup \mathbb{C}P^2$ cho thấy điều kiện này là cần thiết. Đa tạp này là biên của $[0, 1] \times \mathbb{C}P^2$ với định hướng sai ở một đầu, và nó có ký số $2$.
:::

::: answer chk:cobd-computing
1. Đường chéo bằng $0$. Hãy cộng vectơ cơ sở thứ hai vào vectơ thứ nhất. Ma trận trở thành $\begin{pmatrix} 2 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix}$ với phần tử trụ $2$. Phần còn lại là $\frac{1}{2} \begin{pmatrix} -1 & 1 \\ 1 & -1 \end{pmatrix}$ với phần tử trụ $-\frac{1}{2}$, và sau đó chỉ còn $0$. Ký số bằng $0$. Dạng này suy biến: vectơ $(1, 0, -1)$ trực giao với mọi vectơ.
2. Đó là $x_8$, $x_6x_2$, $x_4^2$, $x_4x_2^2$ và $x_2^4$. Phần tử sinh $x_5$ cần một phần tử đi kèm có bậc $3$, và không có phần tử nào như vậy.
3. Có. Đa tạp $\mathbb{C}P^1 = S^2$ là biên của $D^3$. Vậy tích này là biên của $D^3 \times \mathbb{C}P^3$.
:::

## Bài tập

::: solution exr:cobd-three-two
Một mặt cầu bỏ đi năm đĩa mở có năm đường tròn biên. Gọi ba đường tròn trong số đó là phần đầu và hai đường tròn là phần cuối, và cho các đường tròn các định hướng mà định nghĩa đòi hỏi. Trong trường hợp tổng quát, cho $W$ là một cobordism như vậy. Hãy đóng năm đường tròn bằng các đĩa. Ta được một mặt đóng liên thông có định hướng có một giống $g \geq 0$ nào đó, nên
$$ \chi(W) = 2 - 2g - 5 = -3 - 2g . $$
Mỗi $g \geq 0$ đều xuất hiện. Vậy các số cần tìm là $-3, -5, -7, \dots$, và mặt cầu bỏ đi năm đĩa có $\chi = -3$.
:::

::: solution exr:cobd-zero
(a) Ta có $[M] = 1 + 1 + 1 - 1 = 2$ và $[M'] = 2$. Vậy hai đa tạp này cobordant với nhau.

(b) Một đoạn thẳng có hai đầu mang dấu ngược nhau trong $\partial W = M' - M$. Nếu cả hai đầu nằm trong $M$ thì dấu của chúng trong $M$ ngược nhau. Nếu một đầu nằm trong $M$ và đầu kia nằm trong $M'$ thì chúng có cùng dấu. Nếu cả hai đầu nằm trong $M'$ thì các dấu trong $M'$ ngược nhau. Ở đây $M'$ chỉ có các điểm dương, nên không có đoạn thẳng nào có cả hai đầu trong $M'$. Vậy cả hai điểm của $M'$ được nối với các điểm dương của $M$, và điểm dương còn lại của $M$ được nối với điểm âm. Các số lần lượt là $1$, $2$ và $0$.

(c) Xét điểm âm của $M'$. Trường hợp thứ nhất: nó được nối với điểm âm của $M$. Khi đó chỉ còn lại các điểm dương, và các số lần lượt là $0$, $4$ và $0$. Trường hợp thứ hai: nó được nối với một điểm dương của $M'$. Khi đó điểm âm của $M$ được nối với một điểm dương của $M$. Mỗi bên còn lại hai điểm dương, và các số lần lượt là $1$, $2$ và $1$.
:::

::: solution exr:cobd-sphere-two
Quả cầu $D^{n+1}$ là một đa tạp như vậy. Để có đa tạp kia, lấy đa tạp đóng $S^1 \times S^n$ và bỏ đi một quả cầu mở. Biên của nó là $S^n$, và nó liên thông và định hướng được. Quả cầu co rút được. Trong $S^1 \times S^n$, đường tròn $S^1 \times \{w\}$ không gặp một quả cầu nhỏ. Phép chiếu lên $S^1$ hạn chế trên đường tròn này có bậc $1$, cả sau khi ta bỏ quả cầu đó đi. Vậy nhóm đồng điều thứ nhất của đa tạp thứ hai khác $0$, và hai đa tạp không vi phôi với nhau.

Có vô số đa tạp như vậy. Lấy một đa tạp đóng liên thông có định hướng $X_g$, là tổng liên thông của $g$ bản sao của $S^1 \times S^n$, và bỏ đi một quả cầu mở. Theo @prop:tubn-sum-homology, số chiều của $H^1(X_g; \mathbb{R})$ là $g$ với $n \geq 2$ và là $2g$ với $n = 1$. Việc bỏ đi một quả cầu không làm thay đổi $H^1$, vì khi dán lại quả cầu, ta dán một ô có số chiều $n + 1$ dọc theo một mặt cầu có số chiều $n$, và với $n = 1$, đường tròn này là một biên.
:::

::: solution exr:cobd-sphere-signature
*Từ định nghĩa.* Ta có $H^{2k}(S^{4k}; \mathbb{R}) = 0$ với $k \geq 1$, nên dạng này xác định trên không gian không và có ký số $0$. Với $S^{2k} \times S^{2k}$, cho $x$ và $y$ là các lớp sinh ra từ các phần tử sinh của hai nhân tử. Khi đó $x^2 = y^2 = 0$, và $x \smile y = y \smile x$ là một phần tử sinh trong bậc cao nhất. Ma trận là $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, sai khác một dấu phụ thuộc vào định hướng. Dạng này có vectơ dương $(1, 1)$ và vectơ âm $(1, -1)$ trực giao với nó. Vậy $\sigma = 0$.

*Từ định lý.* Ta có $S^{4k} = \partial D^{4k+1}$ và $S^{2k} \times S^{2k} = \partial(D^{2k+1} \times S^{2k})$. Cả hai đa tạp là biên của các đa tạp compact có định hướng, nên phần 2 cho $\sigma = 0$. Với tích này, phần 3 cũng cho kết quả đó, vì $\sigma(S^{2k}) \sigma(S^{2k}) = 0$.
:::

::: solution exr:cobd-one
(a) Đây là phần 2 của @prop:cobd-low. Một đa tạp đóng 1 chiều là một hợp hữu hạn của các đường tròn, và mỗi đường tròn là biên của một đĩa với định hướng phù hợp.

(b) Cho $W$ là một mặt compact liên thông với hai đường tròn biên. Hãy dán hai đĩa vào hai đường tròn này. Kết quả $\Sigma$ là một mặt đóng liên thông, và $W$ là $\Sigma$ bỏ đi hai đĩa mở. Áp dụng @cor:tubn-disc-complement hai lần, ta thấy $W$ chỉ phụ thuộc vào $\Sigma$, sai khác một vi phôi. Với đĩa thứ hai, ta áp dụng hệ quả này trong phần trong của $\Sigma$ bỏ đi đĩa đóng thứ nhất. Do đó danh sách là: $\#^g \, T^2$ bỏ đi hai đĩa với $g \geq 0$, và $\#^h \, \mathbb{R}P^2$ bỏ đi hai đĩa với $h \geq 1$. Các mặt $\Sigma$ đôi một không vi phôi với nhau. Các mặt $W$ cũng đôi một không vi phôi với nhau. Thật vậy, một vi phôi từ $W$ đến $W'$ mở rộng được lên các mặt đóng, vì một vi phôi của một đường tròn mở rộng được lên đĩa.

Mặt $W$ định hướng được khi và chỉ khi $\Sigma$ định hướng được, tức là đúng với họ thứ nhất. Ta có $\chi(W) = \chi(\Sigma) - 2$. Giá trị lớn nhất của $\chi(\Sigma)$ là $2$, đạt được tại mặt cầu. Vậy hình trụ có đặc trưng Euler lớn nhất, $\chi = 0$. Giá trị tiếp theo là $\chi = -1$, ứng với một dải Möbius bỏ đi một đĩa mở.
:::

::: solution exr:cobd-handlebody
Biên của $D^3$ là một mặt cầu. Một quai chỉ số $1$ bỏ hai đĩa mở khỏi mặt biên và đưa vào một cái ống $D^1 \times S^1$. Một mặt liên thông bỏ đi hai đĩa rời nhau vẫn liên thông, còn cái ống liên thông và chạm vào mặt đó. Vậy $\partial V_g$ vẫn liên thông. Vì $V_g$ định hướng được, biên của nó định hướng được. Để tìm $\chi$, ta dùng @eq:hndl-euler-boundary. Quả cầu có $\chi = 1$, và mỗi quai chỉ số $1$ làm số này giảm đi $1$. Vậy $\chi(\partial V_g) = 2\chi(V_g) = 2(1 - g)$.

Cho $\Sigma$ là một mặt đóng liên thông có định hướng. Theo @thm:hndl-surfaces, sai khác một vi phôi, mặt này được xác định bởi đặc trưng Euler $2 - 2g$ của nó. Vậy $\Sigma \cong \partial V_g$. Nếu vi phôi này đảo ngược định hướng, hãy dùng $-V_g$. Điều này cũng đúng với một mặt đóng có định hướng có nhiều thành phần liên thông: hãy lấy hợp rời.
:::

::: solution exr:cobd-rp-odd
(a) Trên $M \times [-1, 1]$, đặt $\hat\tau(x, t) = (\tau(x), -t)$. Đây là một vi phôi không có điểm bất động, và $\hat\tau \circ \hat\tau = \mathrm{id}$. Gọi $W$ là không gian thương, trong đó $(x, t)$ và $\hat\tau(x, t)$ là một điểm. Mỗi điểm có một lân cận $V$ với $V \cap \hat\tau(V) = \emptyset$, và phép chiếu là đơn ánh trên $V$. Vậy $W$ là một đa tạp có biên, và phép chiếu là một phủ hai lá. Không gian $W$ là Hausdorff, vì hai quỹ đạo khác nhau, mỗi quỹ đạo gồm hai điểm, có các lân cận rời nhau. Đa tạp $W$ compact vì nó là ảnh của một không gian compact. Biên của nó là thương của $M \times \{-1, 1\}$. Mỗi quỹ đạo trong tập này có đúng một điểm $(x, 1)$. Vậy $\partial W \cong M$.

(b) Đặt $\tau([z]) = [iz]$ với $z \in \mathbb{C}^k$, $|z| = 1$. Ánh xạ này được xác định tốt, vì $i(-z) = -(iz)$, và nó là một vi phôi. Ta có $\tau(\tau([z])) = [-z] = [z]$. Một điểm bất động sẽ có $iz = z$ hoặc $iz = -z$, và điều này không thể xảy ra với $z \neq 0$. Vậy $\mathbb{R}P^{2k-1}$ là biên.
:::

::: solution exr:cobd-double
Đa tạp nhân đôi $D(W)$ là một đa tạp đóng có số chiều lẻ $\dim M + 1$. Vậy $\chi(D(W)) = 0$ theo @prop:pdual-odd-euler. Nó là hợp của hai bản sao của $W$ có giao là $M$. Ta làm cho hai bản sao lớn hơn bằng các vành cổ. Khi đó dãy Mayer-Vietoris (@thm:exc-mayer-vietoris) cho
$$ 0 = \chi(D(W)) = 2\chi(W) - \chi(M) . $$
Vậy $\chi(M) = 2\chi(W)$ là số chẵn.
:::

::: solution exr:cobd-sum-signature
(a) Theo @eq:cobd-sum, $[M \mathbin{\#} N] = [M] + [N]$ trong $\Omega_{4k}$. Theo @thm:cobd-signature, $\sigma$ là một đồng cấu trên nhóm này.

(b) Cho $M$ là một đa tạp như vậy. Hãy chéo hóa dạng của nó: dạng này có $p$ bình phương dương và $q$ bình phương âm, và $p + q = b$ vì dạng này không suy biến. Vậy $s = p - q$ thỏa mãn $|s| \leq b$, và $b - s = 2q$ là số chẵn.

Bây giờ giả sử $|s| \leq b$ và $s \equiv b$ modulo $2$. Khi đó $p = (b + s)/2$ và $q = (b - s)/2$ là các số nguyên không âm. Với $b = 0$, lấy $S^4$. Nếu không, lấy tổng liên thông của $p$ bản sao của $\mathbb{C}P^2$ và $q$ bản sao của $-\mathbb{C}P^2$. Theo @prop:tubn-sum-homology, các số chiều của $H^2$ cộng lại thành $p + q = b$. Theo (a), ký số là $p - q = s$.
:::

::: solution exr:cobd-cp-signature
Cho $a$ và $b$ là các phần tử sinh của $H^2$ của hai nhân tử. Trong $\mathbb{C}P^2 \times \mathbb{C}P^2$, ta có $a^3 = b^3 = 0$ và $\langle a^2b^2, [M] \rangle = 1$. Các lớp $a^2, ab, b^2$ là một cơ sở của $H^4$ theo công thức Künneth. Các tích là $a^2 \cdot b^2 = 1$, $ab \cdot ab = 1$, và mọi tích khác bằng $0$. Hai ma trận là
$$ \begin{pmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 0 \end{pmatrix} \quad \text{và} \quad \begin{pmatrix} 1 \end{pmatrix} . $$
Ma trận thứ nhất là tổng trực giao của $(1)$ trên $ab$ và của $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ trên $a^2, b^2$. Vậy ký số của nó là $1 + 0 = 1$. Ma trận thứ hai là dạng của $\mathbb{C}P^4$ trên $H^4$, không gian sinh bởi $a^2$, và ký số của nó là $1$. Phần 3 của @thm:cobd-signature cho $1 \cdot 1 = 1$ với tích này, phù hợp với kết quả trên.

Hợp rời có ký số $1 - 1 = 0$. Vậy ký số không ngăn cản hợp rời này là biên. Ký số cũng không cho phép kết luận rằng nó là biên. Thật ra nó không phải là biên của một đa tạp compact có định hướng: theo @thm:cobd-ring, các lớp của $\mathbb{C}P^2 \times \mathbb{C}P^2$ và $\mathbb{C}P^4$ độc lập tuyến tính.
:::

::: solution exr:cobd-cube
(a) Các nghịch ảnh của $1$ là $\zeta^j$ với $j = 0, 1, 2$, trong đó $\zeta = e^{2\pi i/3}$. Đạo hàm là phép nhân với $3z^2$. Vậy khung pháp tại $z$ là $(1/(3z^2), \ i/(3z^2))$. Tại $z = \zeta^j$, ta có $\zeta^{-2j} = \zeta^j$, nên vectơ thứ nhất là $\frac{1}{3} \zeta^j$. Vectơ này hướng ra xa $0$, và vectơ thứ hai là vectơ thứ nhất quay $90$ độ ngược chiều kim đồng hồ. Ba điểm mang dấu $+$, và bậc bằng $3$. Trong hình vẽ, ba khung pháp nhận được từ nhau bằng một phép quay $120$ độ.

(b) Cobordism này là $W = \{ (s, z) : z^3 = e^{is} \}$. Nó gồm ba cung $z = e^{i(s + 2\pi j)/3}$. Cung thứ $j$ bắt đầu tại $\zeta^j$ và kết thúc tại $\zeta^{j+1}$, với $\zeta^3 = \zeta^0$. Vậy các điểm đổi chỗ theo một chu trình. (Để có các tích ở gần hai đầu, hãy cho $s$ đứng yên ở đó.) Vectơ thứ nhất của khung pháp là $\frac{1}{3} z^{-2} = \frac{1}{3} e^{-2i(s + 2\pi j)/3}$. Trong khi điểm di chuyển $120$ độ ngược chiều kim đồng hồ, khung pháp quay $240$ độ theo chiều kim đồng hồ. So với hướng của bán kính, đó là một vòng trọn vẹn theo chiều kim đồng hồ. Vậy ở cuối đường đi, vectơ thứ nhất lại hướng ra xa $0$, phù hợp với phần (a).
:::

::: solution exr:cobd-sphere-bundle
(a) Hàm $q(v) = |v|^2$ trơn trên đa tạp $E$. Tại $v$ với $|v| = 1$, đạo hàm theo hướng $v$ trong thớ bằng $2$. Vậy $1$ là một giá trị chính quy, và $D(E) = \{ q \leq 1 \}$ là một đa tạp có biên $S(E)$. Đa tạp này compact, vì $B$ compact và các thớ là các quả cầu đóng. Cụ thể, có hữu hạn tập compact phủ $B$ sao cho $E$ tầm thường trên mỗi tập đó, và trên mỗi tập đó $D(E)$ là một tích, sai khác một phép đồng phôi.

(b) Lấy $E = TB$ với một đa tạp đóng $B$. Với $B = S^2$, phân thớ tiếp xúc đơn vị là $SO(3) \cong \mathbb{R}P^3$ theo @ex:cobd-rp3.

(c) Gọi $\tau \colon M \to M$ là ánh xạ đổi chỗ hai điểm của mỗi thớ. Đây là một vi phôi không có điểm bất động. Gọi $E$ là thương của $M \times \mathbb{R}$ trong đó $(x, t)$ và $(\tau(x), -t)$ là một điểm. Trên một tập mở $V$ của $B$ mà trên đó $M$ tầm thường, ta có $M = V \times \{ \pm 1 \}$, và $E$ là $V \times \mathbb{R}$, nhờ các điểm $(x, 1, t)$. Vậy $E$ là một phân thớ đường thẳng trên $B$, và $|t|$ là một độ dài. Mỗi vectơ có độ dài $1$ là lớp của $(x, 1)$ với đúng một $x \in M$. Vậy $S(E) \cong M$. Đa tạp $D(E)$ là $M \times [-1, 1]$ modulo $(x, t) \sim (\tau(x), -t)$. Đây là đa tạp $W$ của @exr:cobd-rp-odd.
:::

::: solution exr:cobd-points
(a) Lấy $c \colon [0, 1] \to M$ trơn, và hằng ở gần $0$ và ở gần $1$. Phân thớ $c^*TM$ trên $[0, 1]$ tầm thường. Vậy cơ sở tại $x$ mở rộng được thành các cơ sở $b(t)$ của $T_{c(t)}M$, hằng ở gần hai đầu. Đặt $W = \{ (t, c(t)) \} \subset [0, 1] \times M$. Đường thẳng tiếp xúc của $W$ chứa một vectơ có thành phần theo $t$ bằng $1$. Các vectơ $b_i(t)$ có thành phần theo $t$ bằng $0$, nên chúng là một khung pháp của $W$. Vậy $(W, b)$ là một cobordism có khung pháp từ $(x, b(0))$ đến $(y, b(1))$. Hai cơ sở tại $y$ có cùng định hướng được nối bằng một đường đi gồm các cơ sở, vì tập các ma trận có định thức dương liên thông. Một đồng luân của các khung pháp là một cobordism có khung pháp. Vậy với một đường đi $c$ cho trước, lớp chỉ phụ thuộc vào định hướng. Nếu còn các điểm có khung pháp khác, hãy chọn $c$ trong phần bù của chúng. Ta chọn được như vậy vì khi $n \geq 2$, đa tạp $M$ bỏ đi hữu hạn điểm vẫn liên thông.

(b) Lấy một bản đồ có ảnh chứa một quả cầu. Theo (a), ta có thể di chuyển hai điểm bên trong bản đồ đến $(\varepsilon, 0, \dots, 0)$ và $(-\varepsilon, 0, \dots, 0)$, và việc này không làm thay đổi định hướng trong bản đồ. Trong $[0, 1] \times \mathbb{R}^n$, cho $A$ là nửa đường tròn $t^2 + y_1^2 = \varepsilon^2$, $t \geq 0$, $y_2 = \dots = y_n = 0$. Khung pháp của nó là $\frac{1}{\varepsilon}(t, y_1, 0, \dots, 0), \mathbf{e}_2, \dots, \mathbf{e}_n$. Tại điểm $y_1 = \varepsilon$, khung pháp này là $\mathbf{e}_1, \mathbf{e}_2, \dots, \mathbf{e}_n$. Tại $y_1 = -\varepsilon$, nó là $-\mathbf{e}_1, \mathbf{e}_2, \dots, \mathbf{e}_n$. Nửa đường tròn gặp mức $t = 0$ theo một góc vuông, và ta làm cho nó trở thành một tích ở đó. Vậy nó là một cobordism có khung pháp từ hai điểm có định hướng ngược nhau đến $\emptyset$. Theo (a), hai cơ sở có thể là hai cơ sở bất kỳ với các định hướng này.

(c) Cho $(W, w)$ là một cobordism có khung pháp trong $[0, 1] \times M$. Đa tạp $[0, 1] \times M$ có định hướng, nên khung pháp cho $W$ một định hướng. Tổng các dấu của $\partial W$ bằng $0$ (@eq:oint-sum-zero). Tại một điểm với $t = 1$, dấu đó là dấu $\epsilon$ của khung pháp, sai khác một nhân tử chung. Tại một điểm với $t = 0$, dấu đó là $-\epsilon$ với cùng nhân tử, vì vectơ hướng ra ngoài có hướng ngược lại. Vậy hai đầu có cùng tổng các dấu $d$.

Cho $d$ là tổng các dấu của một tập có khung pháp. Nếu tập này có hai điểm mang dấu ngược nhau, hãy dùng (a) để di chuyển một điểm vào một bản đồ của điểm kia. Dấu không thay đổi, vì $M$ có định hướng. Dùng (b) để bỏ cả hai điểm đi. Cuối cùng còn lại $|d|$ điểm có cùng dấu. Hai tập gồm $|d|$ điểm có cùng dấu cobordant với nhau theo (a), khi ta xét lần lượt từng điểm. Vậy tập các lớp là $\mathbb{Z}$. Với $M = S^n$, @thm:cobd-pontryagin cho một song ánh giữa $\pi_n(S^n)$ và $\mathbb{Z}$. Tổng các dấu của các nghịch ảnh của một giá trị chính quy là bậc.

(d) Một cobordism có khung pháp là một đa tạp compact 1 chiều, nên số điểm biên của nó chẵn. Vậy số điểm modulo $2$ là một bất biến, và $\emptyset$ và một điểm nằm trong hai lớp khác nhau. Vì $M$ liên thông và không định hướng được, có một vòng tại $x$ đảo ngược định hướng. Vòng này có thể tránh hữu hạn điểm khác. Theo (a), điểm $x$ với một cơ sở $b$ cobordant với điểm $x$ mang một cơ sở có định hướng ngược lại. Vậy hai điểm có khung pháp bất kỳ cùng nhau là biên: di chuyển một điểm vào một bản đồ của điểm kia, đổi định hướng của nó nếu cần, và dùng (b). Do đó mỗi tập có khung pháp cobordant với $\emptyset$ hoặc với một điểm, và mọi điểm có khung pháp cobordant với nhau.
:::

::: solution exr:cobd-mapping-torus
(a) Biên của $M \times D^2$ là $(-1)^m M \times S^1$ với $m = \dim M$, như trong chứng minh của @thm:cobd-group. Vậy $M \times S^1$ là biên có định hướng của $(-1)^m (M \times D^2)$.

(b) Mọi đối đồng điều đều có hệ số thực. Viết $T = T_\varphi$. Đa tạp này có định hướng, vì $\varphi$ bảo toàn định hướng. Cho $F \subset T$ là thớ tại $t = 0$. Khi đó $H^j(T, F) \cong H^j([0, 1] \times F, \{0, 1\} \times F) \cong H^{j-1}(F)$. Lớp ứng với $a \in H^{j-1}(F)$ được đại diện bởi $\rho'(t) \, dt \wedge \alpha$. Ở đây $\alpha$ là một dạng đóng trong lớp $a$, và $\rho \colon [0, 1] \to [0, 1]$ là một hàm trơn, bằng $0$ ở gần $0$ và bằng $1$ ở gần $1$. Dãy khớp của $(T, F)$ là
$$ H^{2k-1}(F) \xrightarrow{\ \psi\ } H^{2k-1}(F) \xrightarrow{\ \Delta\ } H^{2k}(T) \xrightarrow{\ i^*\ } H^{2k}(F) \xrightarrow{\ \psi\ } H^{2k}(F) . $$
Ánh xạ $\psi$ so sánh hai đầu của $[0, 1] \times F$, nên nó là $\pm (1 - \varphi^*)$. Gọi $L$ là ảnh của $\Delta$.

*Không gian $L$ đẳng hướng.* Hai lớp của $L$ được đại diện bởi $\rho' dt \wedge \alpha$ và $\rho' dt \wedge \alpha'$. Tích bằng $0$ vì $dt \wedge dt = 0$.

*Không gian $L$ có số chiều bằng một nửa.* Theo tính khớp,
$$ \dim L = \dim \operatorname{coker}(1 - \varphi^* | H^{2k-1}(F)) , \qquad \dim H^{2k}(T) - \dim L = \dim \ker(1 - \varphi^* | H^{2k}(F)) . $$
Phép ghép cặp $(a, b) \mapsto \langle a \smile b, [F] \rangle$ giữa $H^{2k-1}(F)$ và $H^{2k}(F)$ không suy biến, và $\varphi^*$ bảo toàn nó. Gọi $\varphi_*$ là nghịch đảo của $\varphi^*$. Khi đó
$$ \langle (a - \varphi^* a) \smile b, [F] \rangle = \langle a \smile (b - \varphi_* b), [F] \rangle . $$
Vậy các lớp $b$ trực giao với ảnh của $1 - \varphi^*$ tạo thành hạt nhân của $1 - \varphi_*$ trên $H^{2k}(F)$. Không gian này trùng với hạt nhân của $1 - \varphi^*$. Số chiều của không gian trực giao là số chiều của đối hạt nhân. Vậy hai số trên bằng nhau, và $\dim H^{2k}(T) = 2 \dim L$. Theo @lem:cobd-half, $\sigma(T) = 0$.
:::

::: solution exr:cobd-rp4
(a) Cho $M = \partial W$ với phép bao hàm $i$. Dọc theo $M$, ta có $TW = \mathbb{R} \oplus TM$ với vectơ hướng ra ngoài ở vị trí thứ nhất. Vậy một vòng trong $M$ đảo ngược định hướng của $M$ khi và chỉ khi nó đảo ngược định hướng của $W$. Điều này có nghĩa là $w_1(M) = i^* w_1(W)$. Lớp cơ bản $[M]$ modulo $2$ là biên của lớp của $(W, M)$, nên $i_*[M] = 0$. Do đó
$$ \langle w_1(M)^n, [M] \rangle = \langle i^* (w_1(W)^n), [M] \rangle = \langle w_1(W)^n, i_*[M] \rangle = 0 . $$
Số này có tính cộng đối với hợp rời. Nếu $M$ và $M'$ cobordant với nhau thì $M \sqcup M'$ là biên, nên hai số của chúng bằng nhau.

(b) Đa tạp $\mathbb{R}P^4$ không định hướng được, nên $w_1(\mathbb{R}P^4)$ khác $0$. Lớp này là phần tử sinh $a$ của $H^1(\mathbb{R}P^4; \mathbb{Z}/2) = \mathbb{Z}/2$. Vì $a^4 \neq 0$, số cần tìm bằng $1$. Với tích, cho $a$ và $b$ là các phần tử sinh từ hai nhân tử, với $a^3 = b^3 = 0$. Khi đó $w_1 = a + b$ và
$$ (a + b)^4 = \tbinom{4}{2} a^2b^2 = 6a^2b^2 = 0 \pmod 2 . $$
Vậy số này bằng $0$. Ở đây ta đã dùng quy tắc đã nêu cho tích.

Xét các cặp $(\chi \bmod 2, \ w_1^4)$. Cặp này là $(1, 1)$ với $\mathbb{R}P^4$ và là $(1, 0)$ với $\mathbb{R}P^2 \times \mathbb{R}P^2$. Với hợp rời, ta được $(0, 1)$, và với $\emptyset$, ta được $(0, 0)$. Bốn cặp này khác nhau, nên chúng ứng với bốn phần tử của $\mathfrak{N}_4$.
:::

::: solution exr:cobd-arf
Ta dùng $\delta$ cho các đường tròn trong $S^{n+2}$, tức là với $n + 1$ vectơ của khung pháp. Khung pháp $v$ và định hướng của $S^{n+2}$ cho $S$ một định hướng. Vậy một đường tròn trong $S$ có một trường pháp tuyến. Ta gán cho mỗi đường tròn chiều $\tau$ sao cho $(v, \nu, \tau)$ dương. Nếu ta thay $\nu$ bằng $-\nu$ thì $\tau$ trở thành $-\tau$. Vòng $(v, \nu, \tau)$ thay đổi bởi một phép quay hằng, nên lớp $\delta_j$ của nó không thay đổi. Do đó $q(C)$ không phụ thuộc vào $\nu$.

Trong phần (e), ta cần $q$ trong một trường hợp tổng quát hơn một chút. Cho $(W, w)$ là một đa tạp 3 chiều có khung pháp trong $[0, 1] \times S^{n+2}$. Có một điểm của mặt cầu mà $W$ không gặp, nên $W$ nằm trong $[0, 1] \times \mathbb{R}^{n+2} \subset \mathbb{R}^{n+3}$. Cho $N \subset W$ là một mặt đóng với một trường pháp tuyến $o$ trong $W$. Với một hợp $C$ của $r$ đường tròn trong $N$, đặt $q_N(C) = \sum_j \delta_j + r$, trong đó $\delta_j \in \pi_1(SO(n+3))$ là lớp của vòng $(w, o, \nu, \tau)$. Tại đầu $N = S$, ta có $o = \partial_t$, và vectơ này là hằng. Vậy ở đó $q_N = q$ theo @lem:cobd-rotations. Các chứng minh của (a) và (b) đúng với $q_N$ khi ta dùng các vectơ $(w, o)$ thay cho $v$.

(a) Ta có thể bỏ các thành phần không có biên của $F$. Gọi $r$ là số đường tròn của $C = \partial F$. Ta dùng cách đếm trong phần 2 của chứng minh của @thm:cobd-hopf-classes, với $F$ thay cho $P$ và trường hướng ra ngoài $\nu$ thay cho $o$. Miền $F$ có một cơ sở dương $(a_1, a_2)$ của các mặt phẳng tiếp xúc, và các vòng của $(v, a_1, a_2)$ trên $\partial F$ có tổng bằng $0$. Với các số vòng quay $\rho_j$, ta suy ra $\sum \delta_j = \sum \rho_j$ modulo $2$. Các không điểm trên mặt đóng $\hat F$ cho $r + \sum_j \rho_j = \chi(\hat F)$, và số này chẵn. Vậy $q(C) = \sum_j \delta_j + r = 0$.

(b) *Tổng của các vòng.* Tại một giao điểm, gọi các chiều của $C$ và $C'$ là $\tau$ và $\tau'$. Chúng sinh ra mặt phẳng tiếp xúc, nên góc $\theta$ giữa chúng nhỏ hơn $180$ độ. Trước hết, bằng một đồng luân, ta làm cho khung pháp $v$ và mêtric trở thành hằng ở gần giao điểm. Phép làm trơn cắt cả hai đường tròn tại giao điểm. Nó thêm vào một đường ngắn mà trên đó vectơ chỉ hướng quay từ $\tau$ đến $\tau'$ một góc $\theta$, và một đường ngắn mà trên đó vectơ chỉ hướng quay từ $\tau'$ đến $\tau$ một góc $-\theta$. Hai đường đi gồm các khung này là cùng một đường đi theo hai chiều ngược nhau. Vậy trong $H_1(SO(n+2)) = \pi_1(SO(n+2))$, tổng của các vòng của $C''$ là tổng của các vòng của $C$ và $C'$.

*Số đường tròn.* Hãy làm trơn lần lượt từng giao điểm. Nếu hai cung thuộc cùng một đường tròn thì phép làm trơn cắt đường tròn đó thành hai. Nếu chúng thuộc hai đường tròn thì phép làm trơn nối hai đường tròn đó thành một. Ở đây ta dùng việc các chiều khớp với nhau. Vậy số đường tròn thay đổi một lượng bằng $\#(C \cap C')$ modulo $2$. Kết hợp hai kết quả này, ta được công thức cho $q(C'')$.

*Hàm trên đồng điều.* Modulo $2$, lớp của $C''$ là $[C] + [C']$, vì $C''$ khác $C \cup C'$ bởi các biên của các tam giác nhỏ. Các đường tròn chuẩn sinh ra $H_1(S; \mathbb{Z}/2)$, nên nhờ phép làm trơn, mỗi lớp được đại diện bởi một $C$ nào đó. Cho $C$ và $C'$ đại diện cho cùng một lớp $x$. Hãy di chuyển $C'$ một ít để nó hoành với $C$. Việc này không làm thay đổi $q(C')$. Số $\#(C \cap C')$ là $x \cdot x = 0$ modulo $2$, vì ta có thể đẩy $C$ ra khỏi chính nó dọc theo $\nu$. Kết quả $C''$ của phép làm trơn có lớp $0$. Vậy mỗi đường cong đóng trong $S$ hoành với $C''$ cắt $C''$ một số chẵn lần. Hãy tô màu các điểm của $S \setminus C''$ trong mỗi thành phần liên thông của $S$ theo tính chẵn lẻ của số lần cắt $C''$ trên một đường đi từ một điểm gốc trong cùng thành phần đó. Màu thay đổi tại mỗi đường tròn của $C''$. Vậy $C''$ là biên của miền $F$ gồm các điểm có một màu, và $q(C'') = 0$ theo (a). Do đó $q(C) + q(C') + 0 = 0$, tức là $q(C) = q(C')$. Vậy $q$ là một hàm trên $H_1(S; \mathbb{Z}/2)$, và công thức cho các phép làm trơn là công thức của bài tập.

(c) Cho $W$ là $[0, 1] \times S$ với một quai $D^2 \times D^1$ chỉ số $2$ được gắn vào biên trên dọc theo $C$, với dải cho bởi $\nu$. Đây là vết của phẫu thuật.

*Đa tạp $W$ nằm trong $[0, 1] \times S^{n+2}$.* Phép chiếu lên $S$ mở rộng được thành một ánh xạ $W \to S^{n+2}$, vì $S^{n+2}$ đơn liên. Cùng với một hàm vào $[0, 1]$ bằng $0$ và $1$ trên hai đầu, ta được một ánh xạ từ $W$ vào $[0, 1] \times S^{n+2}$. Vì $n + 2 \geq 2 \cdot 2 + 1$, ta làm cho nó trở thành một phép nhúng trên biên trên, rồi trở thành một tích ở gần hai đầu. Vì $n + 3 \geq 7 = 2 \cdot 3 + 1$, ta làm cho nó trở thành một phép nhúng của $W$ mà không thay đổi nó ở gần hai đầu. Đây là phương pháp của @prop:trnv-discs, như trong chứng minh của @lem:cobd-one-circle. Ở đây ta dùng $n \geq 4$.

*Khung pháp mở rộng được.* Quai có thể được co về lõi của nó cùng với miền dán. Vậy chỉ cần mở rộng $v$ từ $C$ lên đĩa lõi $D$. Phân thớ pháp của $W$ trên $D$ tầm thường. Cho $u$ là một khung của phân thớ này, và cũng ký hiệu bằng $\nu$ trường trên $D$ vuông góc với $D$ trong $W$ và nối tiếp $\nu$ trên $C$. Trên $C$, ta có $v = u \cdot g$ với một vòng $g$ trong $SO(n)$. Khung pháp $(u, \nu)$ của $D$ làm cho $(C, (u, \nu))$ trở thành một biên có khung pháp, nên số $\delta$ của nó bằng $0$. Số của $(C, (v, \nu))$ là $q(C) = 0$. Hiệu của hai số này là lớp của $g$ trong $\pi_1(SO(n+1))$. Vậy lớp này bằng $0$, và $g$ tầm thường trong $\pi_1(SO(n))$ theo @lem:cobd-rotations. Do đó $v$ đồng luân với $u$ trên $C$, và $v$ mở rộng được lên $D$.

Vậy $W$ là một cobordism có khung pháp từ $S$ đến mặt $S'$ sau phẫu thuật. Đặc trưng Euler của $S'$ lớn hơn đặc trưng Euler của $S$ là $2$. Mặt $S'$ liên thông, vì $S \setminus C$ liên thông. Vậy giống của $S'$ bằng giống của $S$ trừ đi $1$.

(d) *Liên thông.* Một quai chỉ số $1$, được gắn với định hướng phù hợp, nối hai thành phần liên thông. Phép dựng của (c) đặt nó vào không gian, và khung pháp mở rộng được vì $SO(n)$ liên thông. Vậy giả sử $S$ liên thông.

*Giống 0.* Khi đó $S$ là một mặt cầu, và ta có thể đặt $W = [0, 1] \times S \cup D^3$ như trong (c), vì $S^2 \to S^{n+2}$ đồng luân với một ánh xạ hằng. Khung pháp mở rộng được lên $D^3$ nếu $\pi_2(SO(n)) = 0$, tức là nếu mỗi ánh xạ $S^2 \to SO(n)$ đồng luân với một ánh xạ hằng. Với $n = 3$, một ánh xạ như vậy nâng được lên $S^3$, là phủ kép của $SO(3)$. Một ánh xạ trơn $S^2 \to S^3$ không nhận một điểm nào đó làm giá trị, nên nó đồng luân với một ánh xạ hằng. Bước từ $n$ đến $n + 1$ là bước trong @lem:cobd-rotations: tập $Z$ ở đó có đối chiều $n \geq 3$. Vậy ta có thể đẩy một ánh xạ $S^2 \to SO(n + 1)$ ra khỏi $Z$, rồi đưa nó vào $SO(n)$. Vậy một mặt cầu có khung pháp cobordant với $\emptyset$.

*Một đường tròn cho mỗi lớp.* Cho $x \neq 0$ là một lớp trong $H_1(S; \mathbb{Z}/2)$, và cho $C$ đại diện cho $x$ với số đường tròn ít nhất có thể. Nếu $C$ có từ hai đường tròn trở lên thì có một cung nối hai đường tròn khác nhau và không gặp $C$ ở giữa. Nếu không có cung như vậy thì mỗi thành phần liên thông của $S \setminus C$ sẽ chỉ chạm vào một đường tròn, và khi đó $S$ không liên thông. Hãy cắt hai đường tròn này và nối chúng dọc theo hai phía của cung. Lớp modulo $2$ vẫn như cũ, và số đường tròn giảm đi một. Đây là một mâu thuẫn. Vậy $x$ được đại diện bởi một đường tròn, và đường tròn này không tách $S$, vì $x \neq 0$.

*Rút gọn.* Vậy nếu $q(x) = 0$ với một $x \neq 0$ nào đó thì phần (c) làm giống giảm đi $1$. Nếu giống ít nhất là $2$ và $q(x) = 1$ với mọi $x \neq 0$ thì $q(e_1 + e_2) = 1 + 1 + 0 = 0$, mâu thuẫn. Vậy ta có thể tiếp tục cho đến khi $S$ là một mặt cầu, rồi là $\emptyset$, hoặc là một mặt xuyến với $q = 1$ trên ba lớp khác không.

*Hai mặt xuyến như vậy cobordant với nhau.* Vì $n + 3 \geq 7 > 3 + 3$, ta có thể di chuyển hai cobordism có khung pháp để chúng rời nhau. Vậy hợp rời của các mặt có khung pháp là một phép cộng của các lớp. Cho $T$ và $T'$ là hai mặt xuyến có khung pháp với $q = 1$ trên mọi lớp khác không, và nối chúng thành một mặt $S$ có giống $2$ với cơ sở $e, f, e', f'$. Với $x = e + e'$, ta có $q(x) = 1 + 1 + 0 = 0$. Hãy làm phẫu thuật (c) trên một đường tròn $C$ trong lớp $x$. Đặt $y = f + f'$. Khi đó $q(y) = 0$ và $x \cdot y = 1 + 1 = 0$. Vậy ta có thể đại diện $y$ bằng các đường tròn không gặp $C$. Thật vậy, nếu chúng gặp $C$, hãy lấy hai giao điểm kề nhau trên $C$, cắt tại đó, và nối dọc theo hai phía của cung của $C$ nằm giữa hai điểm đó. Điều tương tự đúng với $e$, vì $x \cdot e = 0$. Các đường tròn này cũng nằm trong mặt xuyến mới $S'$, với cùng các khung pháp. Trong $S'$ ta có $e \cdot y = 1$, nên $y$ khác $0$ trong $S'$, và $q(y) = 0$. Theo bước rút gọn, $S'$ cobordant với $\emptyset$. Vậy $[T] + [T'] = 0$ với mọi $T$ và $T'$ như vậy. Với $T' = T$, ta được $2[T] = 0$. Do đó $[T'] = [T'] + 2[T] = [T]$. Vậy có nhiều nhất hai phần tử.

(e) Cho $(W, w)$ là một cobordism có khung pháp từ $S$ đến $S'$. Theo @cor:mrse-cobordism, có một hàm Morse $h \colon W \to [0, 1]$ với $S = h^{-1}(0)$ và $S' = h^{-1}(1)$, và với một điểm tới hạn trên mỗi mức tới hạn. Với một mức $c$ không tới hạn, đặt $N_c = h^{-1}(c)$ với trường pháp tuyến $o$ theo chiều $h$ tăng, và đặt $q_c = q_{N_c}$ như ở đầu lời giải. Giữa hai mức tới hạn, các mặt và các đường tròn di chuyển liên tục, nên bất biến Arf của $q_c$ không thay đổi. Bây giờ cho $c$ đi qua một mức tới hạn, từ $N$ đến $N'$.

*Chỉ số 0 hoặc 3.* Một mặt cầu nhỏ xuất hiện hoặc biến mất. Việc này không làm thay đổi $H_1$ và $q$.

*Chỉ số 1.* Hai đĩa của $N$ được thay bằng một cái ống. Các đường tròn ở ngoài hai đĩa đi qua mức này một cách liên tục, nên $q$ không thay đổi trên chúng. Nếu hai đĩa nằm trong hai thành phần liên thông khác nhau thì các đường tròn của cơ sở cũ cũng là một cơ sở của $H_1(N'; \mathbb{Z}/2)$. Vậy bất biến vẫn như cũ. Nếu hai đĩa nằm trong cùng một thành phần thì cơ sở có thêm hai phần tử. Một phần tử là đường tròn $e$ quanh ống. Ta có thể di chuyển $e$ xuống biên của một trong hai đĩa trong $N$, nên $q(e) = 0$ theo (a). Phần tử kia là một lớp $f$ đi qua ống một lần, nên $e \cdot f = 1$. Hãy cộng vào $f$ các phần tử của cơ sở cũ để $f$ trực giao với mọi phần tử đó. Tổng mới trong bài tập có thêm một số hạng $q(e)q(f) = 0$. Vậy bất biến Arf vẫn như cũ.

*Chỉ số 2.* Hãy đọc bước này theo chiều ngược lại, với $-h$. Khi đó nó có chỉ số $1$. Trường $o$ trở thành $-o$. Nếu ta cũng thay $\nu$ bằng $-\nu$ thì các khung thay đổi bởi một phép quay hằng, nên $q$ vẫn như cũ.

Vậy $S$ và $S'$ có cùng bất biến Arf.

(f) Trong $\mathbb{R}^3$, cho $U$ là một đường tròn theo nghĩa hình học với một khung pháp $u$ gồm hai vectơ quay thêm một vòng so với $u_0$. Khi đó $\delta(U, u) = 1$, nên $\delta_1 = 0$: vòng $(u, \tau)$ trong $SO(3)$ tầm thường. Trong $\mathbb{R}^3 \times \mathbb{R}^3 = \mathbb{R}^6$, lấy mặt xuyến $S = U \times U$ với khung pháp gồm bốn vectơ, là các vectơ $u$ của cả hai nhân tử. Vậy $n = 4$. Với $n > 4$, hãy thêm $n - 4$ vectơ hằng. Đường tròn $e = U \times \{x\}$ có vectơ pháp tuyến $\nu = \tau(x)$ của nhân tử thứ hai. Dọc theo $e$, các vectơ của nhân tử thứ hai là hằng. Vậy vòng $(v, \nu, \tau)$ là ảnh của $(u, \tau)$, sai khác một phép quay hằng, và vòng này tầm thường. Do đó $q(e) = 0 + 1 = 1$. Theo cùng cách đó, $q(f) = 1$ với $f = \{x\} \times U$, và $e \cdot f = 1$. Bất biến Arf là $q(e)q(f) = 1$.

Theo (e), mặt xuyến này không cobordant với $\emptyset$. Vậy theo (d), có đúng hai lớp. Bất biến Arf có tính cộng đối với hợp rời, và nó cho $\pi_{n+2}(S^n) \cong \mathbb{Z}/2$ với $n \geq 4$.
:::

::: solution exr:cobd-even
Chương trình là phần kiểm thử `TestEven` trong `examples/G9/cobordism/`.

(a) Với nhiều nhất hai số hạng $\pm E_8$ và từ một đến ba bản sao của dạng cuối, 1000 ma trận có các ký số sau.

| ký số | $-16$ | $-8$ | $0$ | $8$ | $16$ |
|---|---|---|---|---|---|
| số lượng các dạng | 77 | 175 | 496 | 170 | 82 |

Vậy số dư duy nhất modulo $8$ là $0$. Với các dạng này, ta đã biết câu trả lời. Một phép trượt không làm thay đổi ký số, và ký số của tổng là $8$ lần số bản sao của $E_8$ trừ đi $8$ lần số bản sao của $-E_8$. Vậy phép tính này kiểm tra @alg:cobd-signature. Một định lý của số học nói rằng ký số của *mỗi* dạng có các phần tử nguyên, đường chéo chẵn và định thức $\pm 1$ chia hết cho $8$. Thí nghiệm này không chứng minh định lý đó.

(b) Với các tổng của từ một đến chín bản sao của $(\pm 1)$, cả tám số dư đều xuất hiện trong 1000 dạng.

| số dư modulo $8$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| số lượng các dạng | 173 | 187 | 83 | 98 | 71 | 79 | 110 | 199 |

Sự khác nhau nằm ở đường chéo. Các dạng này cũng có định thức $\pm 1$, nhưng chúng có một vectơ $x$ với $Q(x, x)$ lẻ. Không phép đổi cơ sở nào làm mất vectơ đó.
:::

::: solution exr:cobd-lean
Một không gian con mà trên đó $Q(x, x) \neq 0$ với mọi $x \neq 0$ chỉ gặp $L$ tại $0$. Vậy số chiều của nó không vượt quá $2r - r = r$. Điều này đúng với $P$ và với $N$, và tổng của hai số chiều này là $2r$.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

open Module

theorem half_isotropic {V : Type*} [AddCommGroup V] [Module ℝ V]
    [FiniteDimensional ℝ V] (B : LinearMap.BilinForm ℝ V)
    (L P N : Submodule ℝ V) (hL : ∀ x ∈ L, ∀ y ∈ L, B x y = 0)
    (hdim : 2 * finrank ℝ L = finrank ℝ V)
    (hP : ∀ x ∈ P, x ≠ 0 → 0 < B x x) (hN : ∀ x ∈ N, x ≠ 0 → B x x < 0)
    (h : IsCompl P N) : finrank ℝ P = finrank ℝ N := by
  have small : ∀ Q : Submodule ℝ V, (∀ x ∈ Q, x ≠ 0 → B x x ≠ 0) →
      finrank ℝ L + finrank ℝ Q ≤ finrank ℝ V := by
    intro Q hQ
    have hd : Disjoint L Q := by
      rw [Submodule.disjoint_def]
      intro x hx hy
      by_contra h0
      exact hQ x hy h0 (hL x hx x hx)
    exact Submodule.finrank_add_finrank_le_of_disjoint hd
  have h1 := small P fun x hx h0 => (hP x hx h0).ne'
  have h2 := small N fun x hx h0 => (hN x hx h0).ne
  have h3 := Submodule.finrank_add_eq_of_isCompl h
  omega
```

Tính đối xứng không được dùng ở đây. Ta cần nó ở một bước trước đó: một dạng đối xứng có một cơ sở mà trong đó nó có dạng chéo, và cơ sở này cho $P$ và $N$.
:::
