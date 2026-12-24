---
title: "Các m-vectơ và đối khối lượng"
source: content/N20-geometric-measure-theory/08-currents/02-curr-comass.md
source_hash: "5109de57"
translator: agent
reviewed_by: ""
---

Một $1$-dạng đo các vectơ, và một vectơ đơn vị cho giá trị không quá độ dài của dạng. Một $m$-dạng đo các mảnh $m$ chiều của mặt phẳng. Mục này cho biết một giá trị như vậy có thể lớn đến đâu, và vì sao câu trả lời không phải là chuẩn Euclid.

## Các m-vectơ đơn

Không gian $\Lambda_m \mathbb{R}^n$ của các $m$-*vectơ* là lũy thừa ngoài của $\mathbb{R}^n$ (@def:wedge-exterior-power). Các tích $e_I = e_{i_1} \wedge \dots \wedge e_{i_m}$ với $i_1 < \dots < i_m$ lập thành một cơ sở, và ta dùng tích trong mà đối với nó cơ sở này trực chuẩn (@prop:wedge-inner). Không gian $\Lambda^m \mathbb{R}^n$ của các $m$-*đối vectơ* là không gian đối ngẫu, với cơ sở đối ngẫu $dx^I$. Một $m$-dạng thay phiên $\varphi$ tác động lên các $m$-vectơ bởi $\langle \varphi, v_1 \wedge \dots \wedge v_m \rangle = \varphi(v_1, \dots, v_m)$. Cả hai không gian đều là $\mathbb{R}$ khi $m = 0$.

Một $m$-vectơ là *đơn* nếu nó là một tích $v_1 \wedge \dots \wedge v_m$; A2 gọi là khả phân (@def:wedge-decomposable). Theo @thm:wedge-gram-volume, độ dài của nó là thể tích của hình hộp nhiều chiều dựng trên các $v_i$, nên $|v_1 \wedge \dots \wedge v_m| \le |v_1| \cdots |v_m|$. Một $m$-vectơ đơn $\xi \ne 0$ bằng $|\xi| \, u_1 \wedge \dots \wedge u_m$ với một cơ sở trực chuẩn của bao tuyến tính của các $v_i$ (@prop:wedge-subspace). Vậy một $m$-vectơ đơn có độ dài đơn vị là một không gian con $m$ chiều cùng với một định hướng.

Mọi $m$-vectơ đều đơn khi $m = 0, 1, n - 1, n$, trong đó mỗi số được coi là đơn. Chỉ trường hợp $m = n - 1$ cần chứng minh. Với $\xi \in \Lambda_{n-1} \mathbb{R}^n$, ánh xạ $v \mapsto v \wedge \xi$ đi vào đường thẳng $\Lambda_n \mathbb{R}^n$. Lấy một cơ sở trực chuẩn $u_1, \dots, u_n$ có $n - 1$ phần tử đầu nằm trong hạt nhân của ánh xạ này. Với $j < n$, hệ số của $\xi$ tại tích của tất cả các $u_i$ với $i \ne j$ là $\pm u_j \wedge \xi = 0$. Vậy $\xi$ là một bội của $u_1 \wedge \dots \wedge u_{n-1}$. Trong $\mathbb{R}^4$, $2$-vectơ $e_1 \wedge e_2 + e_3 \wedge e_4$ không đơn, vì tích của nó với chính nó khác $0$ (@thm:wedge-decomposable).

## Hai chuẩn

::: definition def:curr-comass (Đối khối lượng và chuẩn khối lượng)
**Đối khối lượng** của một $m$-đối vectơ $\varphi$ là
$$ \lVert \varphi \rVert = \sup \{ \langle \varphi, \xi \rangle : \xi \text{ là một } m\text{-vectơ đơn với } |\xi| \le 1 \} . $$ {#eq:curr-comass}
*Chuẩn khối lượng* của một $m$-vectơ $\xi$ là $\lVert \xi \rVert = \sup \{ \langle \varphi, \xi \rangle : \lVert \varphi \rVert \le 1 \}$.
:::

Cả hai đều là chuẩn, vì các tích $e_I$ là đơn.

::: proposition prop:curr-comass-rules (Các quy tắc cho hai chuẩn) {lean="none: Mathlib has the exterior powers of a module but no comass and no mass norm"}
1. Chuẩn khối lượng $\lVert \xi \rVert$ là giá trị nhỏ nhất của $\sum_i |\xi_i|$ trên mọi tổng hữu hạn $\xi = \sum_i \xi_i$ các $m$-vectơ đơn.
2. Ta có $\lVert \varphi \rVert \le |\varphi|$ và $|\xi| \le \lVert \xi \rVert$. Đẳng thức $|\xi| = \lVert \xi \rVert$ xảy ra khi và chỉ khi $\xi$ là đơn.
3. Nếu $m$ là $0$, $1$, $n - 1$ hoặc $n$, thì cả hai chuẩn đều là chuẩn Euclid.
4. Với một $1$-đối vectơ $\alpha$ và một vectơ $v$, ta có $\lVert \alpha \wedge \varphi \rVert \le |\alpha| \, \lVert \varphi \rVert$ và $\lVert v \wedge \xi \rVert \le |v| \, \lVert \xi \rVert$.
5. Với một ánh xạ tuyến tính $L \colon \mathbb{R}^n \to \mathbb{R}^p$ có chuẩn toán tử $\lVert L \rVert$, ta có $\lVert \Lambda_m L \, \xi \rVert \le \lVert L \rVert^m \lVert \xi \rVert$, và $\lVert L^* \psi \rVert \le \lVert L \rVert^m \lVert \psi \rVert$ với $\psi \in \Lambda^m \mathbb{R}^p$.
:::

::: proof
1. Tập $S$ gồm các $m$-vectơ đơn có độ dài $1$ là compact, và $S = -S$. Bao lồi $K$ của nó compact, và là một lân cận của $0$ vì nó chứa mọi $\pm e_I$. Theo @eq:curr-comass, đối khối lượng của $\varphi$ là giá trị lớn nhất của $\varphi$ trên $K$. Vậy $\lVert \xi \rVert \le 1$ với $\xi \in K$. Nếu $\xi \notin K$, thì @thm:hahn-separation-strict cho một $\varphi$ với $\langle \varphi, \xi \rangle > \max_K \varphi = \lVert \varphi \rVert$, và $\lVert \xi \rVert > 1$. Vậy $K$ là hình cầu đơn vị của chuẩn khối lượng. Một điểm của $K$ là một tổng hữu hạn $\sum_i t_i \xi_i$ với $\xi_i \in S$, $t_i \ge 0$ và $\sum_i t_i = 1$. Bằng cách nhân với một số, ta được một tổng với $\sum_i |\xi_i| = \lVert \xi \rVert$, và không tổng nào có giá trị nhỏ hơn vì $\lVert \xi_i \rVert \le |\xi_i|$.
2. Khẳng định thứ nhất là bất đẳng thức Cauchy-Schwarz. Với một tổng như trong phần 1, $|\xi| \le \sum_i |\xi_i|$, nên $|\xi| \le \lVert \xi \rVert$, và hai số này bằng nhau khi $\xi$ là đơn. Nếu $|\xi| = \lVert \xi \rVert$, hãy lấy một tổng có giá trị nhỏ nhất. Khi đó $|\sum_i \xi_i| = \sum_i |\xi_i|$, nên mọi $\xi_i$ đều là bội không âm của một trong số chúng, và $\xi$ là đơn.
3. Mọi $\xi$ đều đơn ở các bậc này, nên $\lVert \xi \rVert = |\xi|$. Cận trên đúng trong @eq:curr-comass được lấy trên toàn bộ hình cầu đơn vị, nên $\lVert \varphi \rVert = |\varphi|$.
4. Cho $\varphi$ có bậc $m - 1$, và cho $\xi$ là một $m$-vectơ đơn có độ dài đơn vị. Ta có thể viết $\xi = u_1 \wedge \dots \wedge u_m$ với các $u_i$ trực chuẩn sao cho $\alpha(u_i) = 0$ khi $i \ge 2$. Khi đó $|\alpha(u_1)| \le |\alpha|$ và
$$ \langle \alpha \wedge \varphi, \xi \rangle = \sum_{j=1}^m (-1)^{j-1} \alpha(u_j) \, \varphi(u_1, \dots, \widehat{u_j}, \dots, u_m) = \alpha(u_1) \, \varphi(u_2, \dots, u_m) \le |\alpha| \, \lVert \varphi \rVert . $$ {#eq:curr-wedge-one}
Với $\xi$ đơn, tích $v \wedge \xi$ là đơn và có độ dài không quá $|v| |\xi|$. Với một $\xi$ tổng quát, hãy cộng lại trên một tổng có giá trị nhỏ nhất như trong phần 1.
5. Với các $u_i$ trực chuẩn, $m$-vectơ $L u_1 \wedge \dots \wedge L u_m$ là đơn, và độ dài của nó không quá $\lVert L \rVert^m$. Phần 1 cho khẳng định đối với $\xi$, và $\langle L^* \psi, \xi \rangle = \langle \psi, \Lambda_m L \, \xi \rangle$ cho khẳng định đối với $\psi$.
:::

::: example ex:curr-two-planes (Hai mặt phẳng trong không gian bốn chiều)
Cho $\varphi = dx^1 \wedge dx^2 + dx^3 \wedge dx^4$ trên $\mathbb{R}^4$. Cho $J$ là phép quay với $J e_1 = e_2$, $J e_2 = -e_1$, $J e_3 = e_4$, $J e_4 = -e_3$. Khi đó $\varphi(v, w) = \langle J v, w \rangle$, và $J$ bảo toàn độ dài. Vậy $\varphi(v, w) \le |v| |w|$, và $\varphi$ có đối khối lượng $1$. Chuẩn Euclid của nó là $\sqrt{2}$. Giá trị $1$ đạt được trên mọi mặt phẳng sinh bởi $v$ và $Jv$. Đó là các đường thẳng phức của $\mathbb{C}^2$.

Với $2$-vectơ $\xi = \lambda \, e_1 \wedge e_2 + \mu \, e_3 \wedge e_4$, chuẩn khối lượng là $|\lambda| + |\mu|$. Nó không quá số này theo phần 1. Nếu $\lambda, \mu \ge 0$, thì $\langle \varphi, \xi \rangle = \lambda + \mu$ cho thấy đẳng thức xảy ra, và với các dấu khác ta cần đổi dấu trong $\varphi$. Ba chuẩn này nằm trong @fig:curr-comass.
:::

::: figure fig:curr-comass {fig=n20-curr-comass width=0.95}
(a) Các mặt cầu đơn vị của ba chuẩn trong mặt phẳng của $\lambda \, e_1 \wedge e_2 + \mu \, e_3 \wedge e_4$: hình vuông của đối khối lượng, đường tròn Euclid, và hình vuông bên trong của chuẩn khối lượng. (b) Các giá trị của $\varphi$ trên hai họ mặt phẳng, sinh bởi $\cos\theta \, e_1 + \sin\theta \, e_3$ và $\cos\theta \, e_2 \pm \sin\theta \, e_4$. Với dấu cộng, mặt phẳng là một đường thẳng phức với mỗi $\theta$.
:::

::: pitfall pit:curr-two-norms (Hai chuẩn trên các dạng)
Một số sách định nghĩa khối lượng của một dòng bằng chuẩn Euclid của các dạng. Hai định nghĩa có thể khác nhau, nhưng chúng trùng nhau với mọi dòng có $m$-vectơ đơn tại hầu hết mọi điểm. Đó là tất cả các dòng của các mặt, và tất cả các dòng có số chiều $0$, $1$, $n - 1$ và $n$.
:::

::: check chk:curr-comass
1. Tính đối khối lượng và chuẩn Euclid của $3 \, dx^1 \wedge dx^2 + 4 \, dx^2 \wedge dx^3$ trên $\mathbb{R}^3$.
2. Vì sao đối khối lượng của $dx^1 \wedge dx^2 + dx^3 \wedge dx^4$ bằng $1$, mặc dù có hai mặt phẳng đơn vị mà mỗi mặt phẳng cho giá trị $1$?
3. Phần 5 dùng ở chỗ nào việc $L$ biến các $m$-vectơ đơn thành các $m$-vectơ đơn?
:::
