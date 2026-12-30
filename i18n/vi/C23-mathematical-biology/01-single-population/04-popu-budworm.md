---
title: Đợt bùng phát và điểm lùi
source: content/C23-mathematical-biology/01-single-population/04-popu-budworm.md
source_hash: "ff68fdae"
translator: agent
reviewed_by: ""
---

Ludwig, Jones và Holling viết một phân tích định tính về các đợt bùng phát của một loài côn trùng, sâu cuốn chồi vân sam, trong một khu rừng [@ludwigjonesholling1978]. Trong một đợt bùng phát, côn trùng còn ít trong nhiều năm. Rồi chỉ sau vài mùa, chúng trở nên rất nhiều. Một mô hình trơn có thể tạo ra một bước nhảy như vậy không, khi các hằng số của nó chỉ thay đổi một chút?

## Mô hình

Ta xét mô hình đã đổi thang đo sau đây. Số ấu trùng $x$ tăng theo luật logistic, và chim ăn chúng với tốc độ $x^2/(1 + x^2)$:
$$ x' = r x \Big( 1 - \frac{x}{q} \Big) - \frac{x^2}{1 + x^2} , \qquad r > 0 , \ q > 0 . $$ {#eq:popu-budworm}
Chim ăn ít ấu trùng khi ấu trùng hiếm, vì khi đó chúng tìm thức ăn khác. Chúng cũng không bao giờ ăn quá một đơn vị ấu trùng trong một đơn vị thời gian. Hằng số $q$ là sức chứa và $r$ là tốc độ tăng trưởng của ấu trùng, cả hai theo đơn vị đã đổi thang đo. Luật trước khi đổi thang đo là $N' = \rho N(1 - N/\kappa) - B N^2/(A^2 + N^2)$, trong đó $A$ là số ấu trùng mà tại đó chim ăn một nửa mức tối đa $B$ của chúng. Với $x = N/A$ và đơn vị thời gian $A/B$, nó trở thành @eq:popu-budworm với $q = \kappa/A$ và $r = \rho A/B$. Nếu cả $\kappa$ và $A$ tăng tỉ lệ với lượng lá, thì $q$ cố định còn $r$ tăng theo khu rừng. Mọi con số trong mục này đều được đặt ra để cho thấy hình dạng của mô hình; chúng không phải là số liệu thật.

Các điểm cân bằng dương là nghiệm của $r(1 - x/q) = x/(1 + x^2)$: một đường thẳng đi xuống gặp một đường cong đi lên rồi đi xuống. Giải theo $r$ ta được
$$ r = R(x) = \frac{q x}{(q - x)(1 + x^2)} , \qquad 0 < x < q , $$ {#eq:popu-budworm-r}
và không có điểm cân bằng nào tại hay phía trên $q$, vì ở đó đường thẳng không dương. Với $0 < x < q$, vế phải của @eq:popu-budworm bằng $x \, (1 - x/q)(r - R(x))$, nên dấu của nó là dấu của $r - R(x)$.

::: theorem thm:popu-budworm-cusp (Đường gấp và điểm lùi) {lean="none: một phép tính với đạo hàm của các hàm hữu tỉ một biến, không được hình thức hóa ở đây"}
Cho $q > 0$ và $r > 0$.

1. Nếu $q \le 3\sqrt3$ thì @eq:popu-budworm có đúng một điểm cân bằng dương.
2. Nếu $q > 3\sqrt3$, có các số $0 < r_-(q) < r_+(q)$ sao cho @eq:popu-budworm có ba điểm cân bằng dương với $r_- < r < r_+$, hai với $r = r_\pm$, và một với các $r$ khác.
3. Đường gấp là
$$ q = \frac{2x^3}{x^2 - 1} , \qquad r = \frac{2x^3}{(1 + x^2)^2} , \qquad x > 1 . $$ {#eq:popu-fold}
Các điểm của nó với $1 < x < \sqrt3$ là các điểm $(q, r_+(q))$ với $q > 3\sqrt3$, và các điểm của nó với $x > \sqrt3$ là các điểm $(q, r_-(q))$. Tại mỗi điểm này hệ số góc là $dr/dq = -(x^2 - 1)^2/(1 + x^2)^3$. Hai nhánh gặp nhau tại $x = \sqrt3$, ở điểm lùi $(q, r) = (3\sqrt3, 3\sqrt3/8)$, và cả hai hệ số góc tiến tới $-1/16$ ở đó.
:::

::: proof
Các điểm cân bằng dương là các nghiệm của $R(x) = r$ trong $(0, q)$. Hàm $R$ liên tục trên $(0, q)$, với $R(x) \to 0$ khi $x \to 0$ và $R(x) \to \infty$ khi $x \to q$. Đạo hàm logarit của nó là
$$ \frac{R'}{R} = \frac{1}{x} + \frac{1}{q - x} - \frac{2x}{1 + x^2} = \frac{S(x)}{x (q - x)(1 + x^2)} , \qquad S(x) = 2x^3 - q x^2 + q . $$
Vậy $R'$ có cùng dấu với $S$ trên $(0, q)$. Với $0 < x \le 1$ ta có $S(x) \ge 2x^3 > 0$. Với $x > 1$ ta có $S(x) = (x^2 - 1)(Q(x) - q)$ với $Q(x) = 2x^3/(x^2 - 1)$. Ở đây
$$ Q'(x) = \frac{2x^2 (x^2 - 3)}{(x^2 - 1)^2} , $$
nên $Q$ giảm trên $(1, \sqrt3]$ từ $\infty$ xuống $Q(\sqrt3) = 3\sqrt3$, và nó tăng trên $[\sqrt3, \infty)$ tới $\infty$.

Nếu $q < 3\sqrt3$ thì $S > 0$ trên $(0, q)$. Nếu $q = 3\sqrt3$ thì $S > 0$ trừ tại đúng một điểm $\sqrt3$. Trong cả hai trường hợp $R$ tăng ngặt từ $0$ tới $\infty$, nên $R(x) = r$ có đúng một nghiệm. Đây là phần 1.

Cho $q > 3\sqrt3$. Khi đó $Q(x) = q$ có hai nghiệm $1 < x_1 < \sqrt3 < x_2$, và $S < 0$ khi và chỉ khi điểm nằm trong $(x_1, x_2)$. Cả hai nằm dưới $q$: ta có $S(q) = q^3 + q > 0$, nên $q \notin [x_1, x_2]$, và không thể có $q < x_1$ vì $x_1 < \sqrt3 < q$. Do đó $R$ tăng trên $(0, x_1]$ từ $0$ tới $r_+ = R(x_1)$, giảm trên $[x_1, x_2]$ tới $r_- = R(x_2)$, và tăng trên $[x_2, q)$ từ $r_-$ tới $\infty$. Ngoài ra $r_- > 0$, vì $R > 0$. Ta đếm các nghiệm của $R(x) = r$ trên ba khoảng. Với $r_- < r < r_+$, mỗi đoạn có một nghiệm, tổng cộng ba nghiệm. Với $r = r_+$, hai đoạn đầu chung nghiệm $x_1$, và với $r = r_-$, hai đoạn cuối chung nghiệm $x_2$, nên có hai nghiệm. Với $r < r_-$ hoặc $r > r_+$, chỉ một đoạn đạt giá trị $r$. Đây là phần 2.

Với phần 3, thay $q = Q(x)$ vào $R(x)$. Khi đó $q - x = x(x^2 + 1)/(x^2 - 1)$, và
$$ R(x) = \frac{2x^3}{x^2 - 1} \cdot \frac{x \, (x^2 - 1)}{x (x^2 + 1)(1 + x^2)} = \frac{2x^3}{(1 + x^2)^2} . $$
Vậy $(q, r_+(q)) = (Q(x_1), F(x_1))$ và $(q, r_-(q)) = (Q(x_2), F(x_2))$ với $F(x) = 2x^3/(1 + x^2)^2$. Khi $q$ chạy trên $(3\sqrt3, \infty)$, $x_1$ chạy trên $(1, \sqrt3)$ và $x_2$ chạy trên $(\sqrt3, \infty)$. Với $x \ne \sqrt3$,
$$ F'(x) = \frac{2x^2 (3 - x^2)}{(1 + x^2)^3} , \qquad \text{nên} \qquad \frac{dr}{dq} = \frac{F'(x)}{Q'(x)} = -\frac{(x^2 - 1)^2}{(1 + x^2)^3} . $$
Khi $x \to \sqrt3$, biểu thức này tiến tới $-4/64 = -1/16$, và $F(\sqrt3) = 6\sqrt3/16 = 3\sqrt3/8$. Cả hai nhánh rời $(3\sqrt3, 3\sqrt3/8)$ về phía $q$ lớn hơn, vì $Q$ tăng về cả hai phía của $\sqrt3$, và chúng có cùng tiếp tuyến ở đó. Vậy đường cong có một điểm lùi tại điểm này.
:::

::: corollary cor:popu-outbreak (Trạng thái ẩn náu, đợt bùng phát và hiện tượng trễ) {lean="none: suy ra từ định lý về điểm lùi, chưa được hình thức hóa"}
Cho $q > 3\sqrt3$, với $x_1 < x_2$ như trong chứng minh. Điểm cân bằng $0$ đẩy. Với $r < r_+$ có một điểm cân bằng hút $a(r) \in (0, x_1)$, trạng thái ẩn náu. Với $r > r_-$ có một điểm cân bằng hút $c(r) \in (x_2, q)$, trạng thái bùng phát. Với $r_- < r < r_+$ cả hai đều tồn tại, và giữa chúng có một điểm cân bằng đẩy $b(r) \in (x_1, x_2)$.
:::

::: proof
Vế phải của @eq:popu-budworm có dấu của $r - R(x)$ trên $(0, q)$, và nó âm phía trên $q$. Gần $0$ nó dương, vì $R(x) \to 0 < r$, nên $0$ đẩy. Theo chứng minh của @thm:popu-budworm-cusp, $R$ ánh xạ tăng $(0, x_1]$ lên $(0, r_+]$, ánh xạ giảm $[x_1, x_2]$ lên $[r_-, r_+]$, và ánh xạ tăng $[x_2, q)$ lên $[r_-, \infty)$. Vậy với $r < r_+$, khoảng thứ nhất có một nghiệm $a < x_1$ của $R(a) = r$, và với $r > r_-$, khoảng thứ ba có một nghiệm $c > x_2$. Vì $R$ tăng qua $a$ và qua $c$, dấu của $r - R$ đổi từ dương sang âm ở đó, nên cả hai hút theo @thm:foe-phase-line. Với $r_- < r < r_+$, đoạn giữa có một nghiệm $b$, và $R$ giảm qua nó, nên dấu đổi từ âm sang dương, và $b$ đẩy.
:::

Mô hình cho thấy một vòng trễ, tức là [[hysteresis|hiện tượng trễ]]. Cho khu rừng lớn lên, sao cho $r$ tăng chậm qua $r_+$ còn $q$ cố định. Trạng thái ẩn náu $a$ và điểm cân bằng ở giữa $b$ gặp nhau tại $x_1$ và biến mất trong một [[saddle-node-bifurcation|rẽ nhánh yên-nút]]. Khi đó số ấu trùng tăng tới trạng thái bùng phát $c > x_2$, một bước nhảy ít nhất bằng $x_2 - x_1$. Khi ấu trùng đã ăn trụi lá cây và $r$ giảm trở lại, đợt bùng phát vẫn kéo dài cho tới khi $r$ xuống dưới $r_-$.

::: example ex:popu-budworm (Vùng hình nêm tại q = 10)
Với $q = 10$, phương trình $Q(x) = q$ là $x^3 - 5x^2 + 5 = 0$, với các nghiệm $x_1 = 1.1378$ và $x_2 = 4.7813$ lớn hơn $1$. Khi đó $r_+ = F(x_1) = 0.5595$ và $r_- = F(x_2) = 0.3840$ (@fig:popu-cusp). Lấy $r = 1/2$, nằm trong vùng hình nêm. Các điểm cân bằng là nghiệm của $r(q - x)(1 + x^2) = qx$, mà ở đây là
$$ x^3 - 10 x^2 + 21 x - 10 = (x - 2)(x^2 - 8x + 5) = 0 . $$
Vậy $a = 4 - \sqrt{11} = 0.6834$, $b = 2$ và $c = 4 + \sqrt{11} = 7.3166$. Các hàm `FoldPoints` và `Equilibria` trong phần ví dụ tính các số này.
:::

::: figure fig:popu-cusp {fig=c23-popu-cusp width=0.8}
Đường gấp @eq:popu-fold của mô hình sâu cuốn chồi trong mặt phẳng của $q$ và $r$. Hai nhánh bắt đầu tại điểm lùi $(3\sqrt3, 3\sqrt3/8) \approx (5.20, 0.65)$. Bên trong vùng hình nêm, mô hình có ba điểm cân bằng dương. Tại $q = 10$, vùng này kéo dài từ $r_- = 0.384$ tới $r_+ = 0.560$.
:::

::: pitfall pit:popu-hysteresis (Gỡ bỏ nguyên nhân không xóa được đợt bùng phát)
Lấy $q = 10$, và cho $r$ tăng từ $0.5$ tới $0.57$, vượt qua $r_+ = 0.5595$. Ấu trùng rời trạng thái ẩn náu gần $0.68$ và ổn định gần mức bùng phát. Bây giờ đưa $r$ trở lại $0.5$. Trạng thái vẫn ở trên $b = 2$, nên theo @cor:popu-outbreak nó đi tới $c = 7.3166$, không phải tới $a = 0.6834$. Muốn chấm dứt đợt bùng phát, $r$ phải xuống dưới $0.384$. Kết luận "cùng các hằng số thì cùng trạng thái" chỉ đúng ở nơi điểm cân bằng là duy nhất, tức là bên ngoài vùng hình nêm.
:::

::: check chk:popu-budworm
1. Chứng tỏ rằng với $q = 5$, mô hình sâu cuốn chồi có đúng một điểm cân bằng dương với mọi $r > 0$.
2. Kiểm tra rằng điểm $x = 2$ của đường gấp cho $q = 16/3$ và $r = 16/25$, và điểm này nằm trên nhánh $r_-$.
3. Với $q = 10$ và $r = 1/2$, hãy quyết định xem một quần thể có 3 ấu trùng tăng hay giảm.
:::
