---
title: "Các hình lập phương dừng"
source: content/N11-elliptic-equations/07-lp-estimates/02-ecz-cubes.md
source_hash: "5685ccd6"
translator: agent
reviewed_by: ""
---

## Cắt, nhìn, dừng

Một *hình lập phương* trong chương này có các cạnh song song với các trục. Với một hình lập phương $Q$, gọi $f_Q = \frac{1}{|Q|} \int_Q f \, dx$ là trung bình của $f$.

Cho $f$ khả tích trên một hình lập phương $Q_0$, và cho $t$ là một mức nằm trên trung bình của $|f|$. Cắt $Q_0$ thành $2^n$ hình lập phương bằng nhau. Nhìn vào từng hình: nếu trung bình của $|f|$ trên hình đó lớn hơn $t$, thì dừng và giữ lại hình đó. Nếu không, lại cắt nó. Cứ tiếp tục như vậy mãi.

Một hình lập phương dừng có trung bình lớn hơn $t$, nhưng không lớn hơn nhiều. Hình lập phương mà từ đó nó được cắt ra đã không dừng. Vậy trung bình trên hình ấy không vượt quá $t$, và một phần chiếm $\frac{1}{2^n}$ thể tích chỉ có thể nâng trung bình lên nhiều nhất là $2^n t$. Tại một điểm không nằm trong hình lập phương dừng nào, mọi trung bình không vượt quá $t$, và ta lấy giới hạn. Vậy $|f| \le t$ ở đó. Các hình dừng lại được gọi là **các hình lập phương dừng** của $f$ ở mức $t$. @fig:ecz-cubes cho thấy chúng với một hàm trong mặt phẳng.

::: figure fig:ecz-cubes {fig=n11-ecz-cubes width=0.95}
Các hình lập phương dừng của một hàm trên hình vuông đơn vị ở hai mức. Hàm này lớn ở gần hai điểm và dọc theo một cung; chỗ đậm là chỗ lớn. (a) $t = 2$. (b) $t = 5$. Mỗi hình ở mức lớn hơn nằm trong một hình ở mức nhỏ hơn.
:::

::: lemma lem:ecz-stopping-cubes (Các hình lập phương dừng)
Cho $Q_0$ là một hình lập phương, $f \in L^1(Q_0)$, $t > 0$ và $t \ge |f|_{Q_0}$, hoặc cho $Q_0 = \mathbb{R}^n$, $f \in L^1(\mathbb{R}^n)$ và $t > 0$. Tồn tại đếm được hình lập phương $Q_1, Q_2, \dots$ trong $Q_0$, đôi một không có điểm trong chung, sao cho
$$ t < |f|_{Q_k} \le 2^n t \quad \text{với mọi } k , \qquad |f| \le t \quad \text{hầu khắp nơi ngoài } \textstyle\bigcup_k Q_k . $$ {#eq:ecz-stop}
Nói riêng,
$$ \sum_k |Q_k| \le \frac1t \int_{\bigcup Q_k} |f| \, dx \le \frac{\lVert f \rVert_1}{t} . $$ {#eq:ecz-stop-volume}
Hơn nữa $f = g + b$, trong đó $g = f$ ngoài các hình lập phương và $g = f_{Q_k}$ trên $Q_k$. Các hàm này thỏa mãn
$$ |g| \le 2^n t \ \text{ hầu khắp nơi} , \qquad \lVert g \rVert_1 \le \lVert f \rVert_1 , \qquad \int_{Q_k} b \, dx = 0 , \qquad \lVert b \rVert_1 \le 2 \lVert f \rVert_1 . $$ {#eq:ecz-split}
:::

::: proof
*Khởi đầu.* Với $Q_0 = \mathbb{R}^n$, phủ không gian bằng các hình lập phương bằng nhau có thể tích ít nhất là $\lVert f \rVert_1 / t$. Trung bình của $|f|$ trên mỗi hình không vượt quá $t$. Vậy ta có thể xét từng hình như $Q_0$.

*Các hình lập phương.* Cắt và dừng như trên. Mỗi hình lập phương dừng $Q$ được cắt ra từ một hình lập phương $Q'$ với $|f|_{Q'} \le t$. Vậy
$$ t < |f|_Q \le \frac{1}{|Q|} \int_{Q'} |f| \, dx = 2^n |f|_{Q'} \le 2^n t . $$
Tất cả các bước gộp lại chỉ có đếm được hình lập phương, và hai hình lập phương dừng không có điểm trong chung.

*Phần bên ngoài.* Cho $x$ không nằm trong hình lập phương dừng nào. Khi đó ở mỗi bước $m$, $x$ nằm trong một hình lập phương $Q^{(m)}$, và $|f|_{Q^{(m)}} \le t$. Các hình này co lại đều về $x$. Nếu $x$ là một điểm Lebesgue của $|f|$, thì theo @prop:ldiff-nicely các trung bình hội tụ về $|f(x)|$, nên $|f(x)| \le t$. Hầu hết mọi điểm là điểm Lebesgue (@thm:ldiff-lebesgue-differentiation).

*Thể tích và phép tách.* Lấy tổng của $|Q_k| < \frac1t \int_{Q_k} |f| \, dx$ theo $k$. Trên $Q_k$ ta có $|g| = |f_{Q_k}| \le |f|_{Q_k} \le 2^n t$, và $\int_{Q_k} |g| \, dx \le \int_{Q_k} |f| \, dx$. Tích phân của $b = f - f_{Q_k}$ trên $Q_k$ bằng $0$.
:::

Phần $g$ là phần *tốt*. Nó bị chặn và vẫn khả tích, nên nó thuộc $L^2$ với
$$ \lVert g \rVert_2^2 \le 2^n t \, \lVert f \rVert_1 . $$ {#eq:ecz-good-l2}
Phần $b$ là phần *xấu*. Nó có thể lớn, nhưng nó chỉ khác $0$ trên một tập có độ đo nhỏ, và nó có trung bình $0$ trên mỗi hình lập phương (@fig:ecz-split). Phần tốt được giao cho lý thuyết trong $L^2$. Với phần xấu, ta dùng điều sau: khi lấy tích phân một hàm có trung bình $0$ với một nhân trơn, các đóng góp gần như triệt tiêu nhau.

::: figure fig:ecz-split {fig=n11-ecz-split width=0.95}
Phép tách một hàm trên $(0, 1)$ ở mức $t = 1$ (nét đứt). (a) $f$, với các khoảng dừng được tô bóng. (b) Phần tốt $g$, không vượt quá $2t$. (c) Phần xấu $b$, có tích phân bằng $0$ trên mỗi khoảng dừng.
:::

::: example ex:ecz-root (Một khoảng)
Lấy $f(x) = x^{-1/2}$ trên $Q_0 = (0, 1)$ và $t = 2$. Trung bình của $f$ trên $(0, a)$ là $2 a^{-1/2}$. Với $a = 1$, trung bình này là $2 = t$, nên ta được phép bắt đầu. Lần cắt thứ nhất cho ta $(0, \frac12)$ với trung bình $2\sqrt2 \approx 2.83 > 2$. Khoảng này dừng. Trên $(\frac12, 1)$ ta có $f \le \sqrt2$, nên không có gì dừng ở đó. Có một khoảng dừng, $(0, \frac12)$. Phần tốt là $2\sqrt2$ trên khoảng này và $x^{-1/2}$ trên phần còn lại, và $2\sqrt2 \le 2t = 4$.
:::

Trong ví dụ, tập mà trên đó $|f| > t$ là $(0, \frac14)$, còn khoảng dừng dài gấp đôi. Đây là bức tranh tổng quát. Các hình lập phương dừng phủ $\{ |f| > t \}$, sai khác một tập có độ đo không, và chúng có thể lớn hơn, vì các hình lập phương phải có chỗ cho một trung bình gần $t$. Sai khác các hằng số, chúng là tập mà trên đó hàm cực đại của $f$ lớn (@exr:ecz-cubes-maximal).

::: check chk:ecz-cubes
1. Hãy tìm các khoảng dừng của hàm chỉ thị của $(0, \frac12)$ trên $(0, 1)$ ở các mức $\frac12$ và $\frac34$.
2. Trong @ex:ecz-root, lấy $t = 4$. Khoảng nào dừng?
3. Vì sao @lem:ecz-stopping-cubes cần $t \ge |f|_{Q_0}$ với một hình lập phương $Q_0$?
4. Cho $s < t$. Hãy chứng tỏ rằng mỗi hình lập phương dừng ở mức $t$ nằm trong một hình lập phương dừng ở mức $s$.
:::
