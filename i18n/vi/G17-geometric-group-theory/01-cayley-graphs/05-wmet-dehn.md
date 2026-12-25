---
title: "Diện tích của một hệ thức"
source: content/G17-geometric-group-theory/01-cayley-graphs/05-wmet-dehn.md
source_hash: "ff926709"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Z}^2$, từ $x^n y^n x^{-n} y^{-n}$ gọi tên $1$. Vòng của nó là biên của một hình vuông cạnh $n$. Để chứng minh hệ thức này từ $xy = yx$, bạn lấp hình vuông bằng các hình vuông đơn vị, mỗi lần dùng từ quan hệ một hình. Bạn cần bao nhiêu hình?

## Diện tích

Trong mục này, $\langle S \mid R \rangle$ là một phép trình bày hữu hạn của $G$, và $M$ là độ dài lớn nhất của một từ quan hệ.

::: definition def:wmet-area (Diện tích của một từ)
Cho $w$ là một từ trong $S$ với $w = 1$ trong $G$. **Diện tích của một từ** $w$, viết là $\operatorname{Area}(w)$, là số $N$ nhỏ nhất mà có các $u_i \in F(S)$, $r_i \in R$ và $\varepsilon_i = \pm 1$ với
$$ w = \prod_{i=1}^{N} u_i r_i^{\varepsilon_i} u_i^{-1} \quad \text{trong } F(S) . $$ {#eq:wmet-area}
:::

Một tích như vậy tồn tại, vì $w \in \langle\langle R \rangle\rangle$. Theo định nghĩa, các từ $w$, $w^{-1}$ và $uwu^{-1}$ có cùng diện tích, và $\operatorname{Area}(vw) \le \operatorname{Area}(v) + \operatorname{Area}(w)$. Nói bằng hình vẽ, $u r u^{-1}$ là một đĩa trên một que. Trong một tích các phần tử như thế, các que gấp lại với nhau và các đĩa lấp vòng của $w$ (@fig:wmet-area).

::: figure fig:wmet-area {fig=g17-wmet-area width=0.95}
Vòng của $x^3 y^3 x^{-3} y^{-3}$ trong đồ thị Cayley của $\mathbb{Z}^2$, với các cạnh từ $g$ đến $gx$, sang phải, và đến $gy$, lên trên. (a) Vòng này được lấp bởi chín hình vuông. Các số cho thứ tự của tích trong chứng minh của @prop:wmet-area-square, và đường đi đậm là que $u_3 = x^2y^2$ của hình vuông $3$. (b) Nếu bạn bỏ hình vuông $1$ đi, tám hình vuông lấp vòng còn lại $x^2 y x y^2 x^{-3} y^{-3}$.
:::

::: proposition prop:wmet-area-square (Diện tích của một hình vuông)
Trong phép trình bày $\langle x, y \mid [x, y] \rangle$ của $\mathbb{Z}^2$, từ $x^n y^n x^{-n} y^{-n}$ có diện tích $n^2$ với mỗi $n \ge 1$.
:::

::: proof
Với cận trên, ta dùng hai đẳng thức, đúng trong mỗi nhóm và suy ra bằng quy nạp theo $n$:
$$ [x^n, h] = \prod_{i=1}^{n} x^{n-i} [x, h] x^{-(n-i)} , \qquad [x, y^n] = \prod_{j=1}^{n} y^{j-1} [x, y] y^{-(j-1)} . $$ {#eq:wmet-commutator-powers}
Với $h = y^n$, chúng viết $[x^n, y^n]$ thành một tích của $n^2$ liên hợp của $[x, y]$.

Với cận dưới, cho $E_{ij}$ là ma trận $3 \times 3$ có phần tử $1$ tại vị trí $(i, j)$ và $0$ ở mọi vị trí khác. Đặt $X = I + E_{12}$, $Y = I + E_{23}$ và $Z = I + E_{13}$. Khi đó $Z^m = I + mE_{13}$, và $Z$ giao hoán với $X$ và $Y$. Nhân ra, ta được $X^nY^n = Z^{n^2} Y^nX^n$, nên $[X^n, Y^n] = Z^{n^2}$, và $[X, Y] = Z$. Cho $\varphi \colon F(\{x, y\}) \to \mathrm{GL}(3, \mathbb{Z})$ đưa $x$ đến $X$ và $y$ đến $Y$. Nó đưa mỗi liên hợp của $[x, y]^{\pm 1}$ đến $Z^{\pm 1}$. Vậy một tích của $N$ liên hợp như thế được đưa đến $Z^m$ với $|m| \le N$. Từ $[x^n, y^n]$ được đưa đến $Z^{n^2}$, nên $N \ge n^2$.
:::

Vậy $x^3y^3x^{-3}y^{-3}$ có diện tích $9$. Cận dưới đến từ một nhóm lớn hơn, trong đó từ quan hệ không bằng $1$ mà nằm trong tâm. @sec:wmet-gallery nghiên cứu nhóm này.

## Hàm Dehn

::: definition def:wmet-dehn-function (Hàm Dehn)
**Hàm Dehn** của phép trình bày là hàm $\delta$ mà $\delta(n)$ là diện tích lớn nhất của một từ $w$ trong $S$ với $\ell(w) \le n$ và $w = 1$ trong $G$.

Với các hàm $f, g \colon \mathbb{N} \to [0, \infty)$, ta viết $f \preceq g$ nếu có một số nguyên $C \ge 1$ sao cho $f(n) \le C g(Cn + C) + Cn + C$ với mọi $n$.
:::

Giá trị lớn nhất này được lấy trên hữu hạn từ. Số hạng tuyến tính trong quan hệ $\preceq$ là cần thiết. Hai phép trình bày $\langle a \mid \varnothing \rangle$ và $\langle a, b \mid b \rangle$ đều cho $\mathbb{Z}$. Phép thứ nhất có $\delta = 0$. Trong phép thứ hai, từ $b^n$ có diện tích $n$, vì đồng cấu đến $\mathbb{Z}$ đếm các chữ cái $b$ đưa mỗi liên hợp của $b^{\pm 1}$ đến $\pm 1$.

::: proposition prop:wmet-dehn-invariant (Sự tăng trưởng của diện tích thuộc về nhóm)
Cho $\delta$ và $\delta'$ là các hàm Dehn của hai phép trình bày hữu hạn $\langle S \mid R \rangle$ và $\langle T \mid Q \rangle$ của cùng một nhóm. Khi đó $\delta \preceq \delta'$ và $\delta' \preceq \delta$.
:::

::: proof
Bằng tính đối xứng, chỉ cần chứng minh $\delta \preceq \delta'$. Lấy các đồng cấu $\alpha \colon F(S) \to F(T)$ và $\beta \colon F(T) \to F(S)$ không làm thay đổi phần tử của $G$ được gọi tên, như trong chứng minh của @prop:wmet-fp-generators. Cho $L$ là độ dài lớn nhất của một từ $\alpha(s)$. Các từ $\beta(q)$ với $q \in Q$ và $s^{-1}\beta(\alpha(s))$ với $s \in S$ gọi tên $1$ trong $G$. Cho $A$ là số lớn nhất trong các diện tích của chúng.

Cho $w = x_1 \cdots x_n$ là một từ trong $S$ với $w = 1$ trong $G$. Khi đó $\alpha(w)$ có độ dài không quá $Ln$, nên nó là một tích của không quá $\delta'(Ln)$ liên hợp của các phần tử $q^{\pm 1}$. Hãy áp dụng $\beta$: từ $\beta(\alpha(w))$ có diện tích không quá $A \delta'(Ln)$. Bây giờ hãy so sánh nó với $w$. Ta có $\beta(\alpha(x_i)) = x_ic_i$, trong đó $c_i$ có diện tích không quá $A$ theo các quy tắc cho diện tích. Trong tích $x_1c_1x_2c_2 \cdots x_nc_n$, hãy chuyển các $c_i$ sang trái. Mỗi phần tử trong đó trở thành một liên hợp, nên $\beta(\alpha(w)) = c_1' \cdots c_n' w$ với $\operatorname{Area}(c_i') \le A$. Vậy $\operatorname{Area}(w) \le A \delta'(Ln) + An$. Vì $\delta'$ là hàm không giảm, $C = \max(A, L, 1)$ là hằng số mà ta cần.
:::

Hàm Dehn của $\mathbb{Z}^2$ tăng như $n^2$. Theo @prop:wmet-area-square, ta có $\delta(4n) \ge n^2$. Theo chiều kia, lấy một từ có độ dài $n$ gọi tên $1$. Từ này có thể được sắp thứ tự bằng không quá $n^2$ lần đổi chỗ các chữ cái đứng cạnh nhau, và mỗi lần đổi chỗ tốn một từ quan hệ. Chương 4 cho thấy rằng các nhóm hyperbolic có hàm Dehn tuyến tính, và phát biểu mệnh đề đảo.

## Bài toán từ

Để biến diện tích thành một thuật toán, ta cần một cận cho độ dài của các que $u_i$ trong @eq:wmet-area.

::: lemma lem:wmet-sticks (Các que ngắn)
Cho $w = 1$ trong $G$, $\ell(w) = n$ và $\operatorname{Area}(w) = N \ge 1$. Khi đó $w$ là một tích như trong @eq:wmet-area với $N$ thừa số và $\ell(u_i) \le 2n + 3MN$ với mỗi $i$.
:::

::: proof
Ta có thể giả sử $w$ là từ rút gọn. Lấy một tích với $N$ thừa số và vẽ nó trong mặt phẳng. Với mỗi $i$, vẽ một que đọc $u_i$ từ một điểm $o$, và ở đầu kia của que vẽ một vòng đọc $r_i^{\varepsilon_i}$ và bao quanh một mặt. Đường đi vòng quanh toàn bộ hình đọc tích này. Nếu từ này không rút gọn, có hai cạnh nối tiếp nhau ở phía ngoài đọc $x$ và $x^{-1}$. Cho cạnh thứ nhất đi từ $a$ đến $b$ và cạnh thứ hai từ $b$ đến $c$. Nếu $c \ne a$, hãy gấp chúng lại với nhau trong mặt phẳng. Nếu $c = a$, chúng bao quanh một phần của hình, hoặc chúng là một cạnh được đi hai lần, và ta cắt bỏ phần này. Trong cả hai trường hợp, từ ở phía ngoài mất cặp $xx^{-1}$, và không có mặt nào được thêm vào. Sau hữu hạn bước, từ ở phía ngoài là rút gọn, nên nó là $w$.

Bây giờ mỗi cạnh nằm trên một mặt hoặc ở phía ngoài, nên có không quá $E = MN + n$ cạnh. Ta tháo dần hình ra. Nếu có một mặt, thì một cạnh $x$ nào đó của một mặt nằm ở phía ngoài. Cho từ ở phía ngoài là $pxq$, và cho biên của mặt này đọc $xv$ từ điểm đầu của $x$. Khi đó $pxq = p(xv)p^{-1} \cdot pv^{-1}q$ trong $F(S)$. Hãy xóa cạnh $x$ và mặt này. Hình còn lại là liên thông, số mặt của nó giảm đi một, và từ ở phía ngoài của nó là $pv^{-1}q$. Khi không còn mặt nào, hình là một cây và từ ở phía ngoài của nó bằng $1$ trong $F(S)$. Vậy $w$ là một tích của không quá $N$ liên hợp $p(xv)p^{-1}$. Từ $p$ chạy dọc theo phía ngoài, đi qua mỗi cạnh không quá hai lần, nên $\ell(p) \le 2E$. Từ $xv$ là một từ quan hệ hoặc nghịch đảo của nó, được đọc từ một điểm xuất phát khác. Điều này làm $p$ thay đổi không quá $M$ chữ cái, và $2E + M \le 2n + 3MN$. Số thừa số là $N$, vì $N$ là diện tích.
:::

Một hàm $f \colon \mathbb{N} \to \mathbb{N}$ là *hàm tính được* nếu có một thuật toán tìm $f(n)$ từ $n$.

::: theorem thm:wmet-word-problem (Bài toán từ và hàm Dehn)
Cho $\langle S \mid R \rangle$ là một phép trình bày hữu hạn với hàm Dehn $\delta$. Bài toán từ của $\langle S \mid R \rangle$ giải được đúng khi có một hàm tính được $f \colon \mathbb{N} \to \mathbb{N}$ sao cho $\delta(n) \le f(n)$ với mọi $n$.
:::

::: proof
Giả sử có $f$, và cho $w$ là một từ có độ dài $n$. Liệt kê mọi tích như trong @eq:wmet-area có không quá $f(n)$ thừa số và với $\ell(u_i) \le 2n + 3Mf(n)$. Danh sách này hữu hạn. Theo @lem:wmet-sticks, nó chứa dạng rút gọn của $w$ nếu $w = 1$ trong $G$, và nếu không thì nó không chứa dạng này.

Bây giờ giả sử có một thuật toán giải bài toán từ. Với một $n$ cho trước, dùng nó để tìm mọi từ có độ dài không quá $n$ mà bằng $1$ trong $G$. Với mỗi từ trong số đó, liệt kê mọi tích như trong @eq:wmet-area, theo một thứ tự cố định nào đó, cho đến khi từ ấy xuất hiện. Cho $f(n)$ là số thừa số lớn nhất trong các tích tìm được. Khi đó $f$ tính được và $\delta(n) \le f(n)$.
:::

Theo định lý Novikov và Boone, có một phép trình bày hữu hạn nào đó có bài toán từ không giải được (@thm:pres-novikov-boone, được phát biểu trong A3 mà không có chứng minh). Cho $\delta$ là hàm Dehn của nó, và cho $f$ là một hàm tính được. Khi đó $\delta(n) > f(n)$ với vô hạn $n$. Nếu không, việc thay đổi $f$ tại hữu hạn chỗ sẽ cho một cận tính được của $\delta$. Vậy không hàm tính được nào của độ dài chặn được số từ quan hệ cần dùng để chứng minh một từ bằng $1$.

::: check chk:wmet-dehn
1. Diện tích của $x^2 y x^{-2} y^{-1}$ trong $\langle x, y \mid [x, y] \rangle$ là bao nhiêu?
2. Trong $\langle a \mid a^3 \rangle$, diện tích của $a^{3k}$ là bao nhiêu?
3. Hàm Dehn của một phép trình bày thỏa $\delta(n) \le 5n + 3$ với mọi $n$. Bài toán từ của nó có giải được không?
:::
