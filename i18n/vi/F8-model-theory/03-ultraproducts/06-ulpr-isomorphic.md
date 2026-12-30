---
title: "Các siêu lũy thừa đẳng cấu"
source: content/F8-model-theory/03-ultraproducts/06-ulpr-isomorphic.md
source_hash: "c583aaec"
translator: agent
reviewed_by: ""
---

Nếu $\mathfrak{M}$ và $\mathfrak{N}$ có các siêu lũy thừa đẳng cấu với nhau, thì $\mathfrak{M} \equiv \mathfrak{N}$, vì một cấu trúc tương đương sơ cấp với mỗi siêu lũy thừa của nó. Mục này nghiên cứu chiều ngược lại.

## Với giả thuyết continuum

[[continuum-hypothesis|Giả thuyết continuum]] nói rằng $2^{\aleph_0} = \aleph_1$ (@def:cof-ch). ZFC không chứng minh cũng không bác bỏ được giả thuyết này, nên ta nêu giả thuyết ấy thành một giả thiết.

::: theorem thm:ulpr-isomorphic-ch (Các siêu lũy thừa đẳng cấu dưới giả thuyết continuum)
Giả sử $2^{\aleph_0} = \aleph_1$. Cho $\mathcal{L}$ là một ngôn ngữ đếm được, cho $\mathfrak{M} \equiv \mathfrak{N}$ là các $\mathcal{L}$-cấu trúc có nhiều nhất $2^{\aleph_0}$ phần tử, và cho $U$ là một siêu lọc không chính trên $\mathbb{N}$. Khi đó $\mathfrak{M}^{\mathbb{N}} / U \cong \mathfrak{N}^{\mathbb{N}} / U$.
:::

::: lean thm:ulpr-isomorphic-ch
:::

Khi cả hai cấu trúc vô hạn, cả hai siêu lũy thừa có $\aleph_1$ phần tử. Vì thế ta có thể liệt kê các phần tử của cả hai thành các dãy có độ dài $\omega_1$, và xử lý chúng lần lượt. Ở mỗi bước chỉ có một số đếm được các phần tử đã được xử lý, và khi đó @thm:ulpr-countable-saturation tìm được một phần tử tương ứng cho phần tử tiếp theo (@fig:ulpr-back-forth).

::: figure fig:ulpr-back-forth {fig=f8-ulpr-back-forth width=0.9}
Một bước của cách xây dựng. Ánh xạ $f_\alpha$ nối một tập đếm được trong siêu lũy thừa bên trái với một tập đếm được trong siêu lũy thừa bên phải. Trước hết phần tử $m_\alpha$ nhận một phần tử tương ứng ở bên phải, sau đó phần tử $n_\alpha$ nhận một phần tử tương ứng ở bên trái. Hình vẽ cho thấy một trong $\omega_1$ bước, và bốn cặp của một ánh xạ có đếm được cặp.
:::

::: proof
Nếu một trong hai cấu trúc hữu hạn, thì $\mathfrak{M} \cong \mathfrak{N}$ theo @cor:mstr-common-extension, và một đẳng cấu tại mỗi chỉ số cho một đẳng cấu giữa các siêu lũy thừa. Vậy ta giả sử cả hai cấu trúc vô hạn.

Đặt $\mathfrak{M}^* = \mathfrak{M}^{\mathbb{N}} / U$ và $\mathfrak{N}^* = \mathfrak{N}^{\mathbb{N}} / U$. Siêu lọc $U$ là chính quy, nên $\lvert M^* \rvert = \lvert M \rvert^{\aleph_0}$ theo @thm:ulpr-size-regular. Từ $\aleph_0 \leq \lvert M \rvert \leq 2^{\aleph_0}$, ta được
$$ 2^{\aleph_0} = \aleph_0^{\aleph_0} \leq \lvert M \rvert^{\aleph_0} \leq (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0} = \aleph_1 . $$
Khẳng định này cũng đúng với $N^*$. Viết $M^* = \{m_\alpha : \alpha < \omega_1\}$ và $N^* = \{n_\alpha : \alpha < \omega_1\}$.

Ta định nghĩa các ánh xạ sơ cấp bộ phận $f_\alpha$ từ $\mathfrak{M}^*$ tới $\mathfrak{N}^*$ có miền xác định đếm được, với $\alpha < \omega_1$, sao cho ánh xạ $f_\beta$ mở rộng ánh xạ $f_\alpha$ khi $\alpha < \beta$.

*Bước đầu.* Lấy $f_0$ là ánh xạ rỗng. Ánh xạ này là sơ cấp bộ phận, vì $\mathfrak{M}^* \equiv \mathfrak{M} \equiv \mathfrak{N} \equiv \mathfrak{N}^*$.

*Bước giới hạn.* Nếu $\alpha$ là một số thứ tự giới hạn, lấy $f_\alpha$ là hợp của các $f_\beta$ với $\beta < \alpha$. Ánh xạ $f_\alpha$ là sơ cấp bộ phận, vì một công thức chỉ liên quan tới hữu hạn phần tử, và các phần tử này nằm trong miền xác định của một $f_\beta$ chung. Miền xác định của $f_\alpha$ là hợp đếm được của các tập đếm được, nên miền này đếm được.

*Bước kế tiếp.* Giả sử đã có $f_\alpha$, với miền xác định $A$. Xét trong $\mathfrak{N}^*$ tập điều kiện
$$ \Sigma(x) = \{ \varphi(x, f_\alpha(a)) : \varphi(x, y) \text{ là một } \mathcal{L}\text{-công thức},\ a \text{ là một bộ trong } A,\ \mathfrak{M}^* \models \varphi(m_\alpha, a) \} . $$
Tập này có đếm được tham số. Cho $\varphi_1, \dots, \varphi_r$ là hữu hạn công thức của tập này, với các bộ $a_1, \dots, a_r$. Khi đó $\exists x \, (\varphi_1(x, a_1) \wedge \dots \wedge \varphi_r(x, a_r))$ đúng trong $\mathfrak{M}^*$. Vì $f_\alpha$ là sơ cấp bộ phận, cùng công thức ấy với các bộ $f_\alpha(a_j)$ đúng trong $\mathfrak{N}^*$. Vậy mỗi phần hữu hạn của $\Sigma$ có nghiệm, và theo @thm:ulpr-countable-saturation có một $n \in N^*$ thỏa mãn $\Sigma$. Đặt $g = f_\alpha \cup \{(m_\alpha, n)\}$. Nếu $m_\alpha = a \in A$, thì công thức $x = f_\alpha(a)$ thuộc $\Sigma$, nên $n = f_\alpha(a)$ và $g$ là một ánh xạ. Với mỗi $\varphi$, một trong hai công thức $\varphi(x, f_\alpha(a))$ và $\neg \varphi(x, f_\alpha(a))$ thuộc $\Sigma$, nên $g$ là sơ cấp bộ phận.

Một ánh xạ sơ cấp bộ phận là đơn ánh, và ánh xạ ngược của ánh xạ ấy cũng là sơ cấp bộ phận. Vậy khi áp dụng cùng lập luận ấy với $g^{-1}$, ta được một phần tử $m \in M^*$ tương ứng với $n_\alpha$, và ta đặt $f_{\alpha + 1} = g \cup \{(m, n_\alpha)\}$.

*Kết thúc.* Hợp $f$ của mọi $f_\alpha$ là sơ cấp bộ phận. Mỗi $m_\alpha$ nằm trong miền xác định của $f$ và mỗi $n_\alpha$ nằm trong ảnh của $f$, nên $f$ là một song ánh từ $M^*$ tới $N^*$ bảo toàn mọi công thức. Đó là một đẳng cấu.
:::

Giả thuyết continuum được dùng ở chỗ liệt kê các phần tử thành một dãy có độ dài $\omega_1$. Nếu $2^{\aleph_0} > \aleph_1$, thì có những bước $\alpha$ mà số phần tử đứng trước là không đếm được, và @thm:ulpr-countable-saturation không nói gì về những tập không đếm được các điều kiện.

::: example ex:ulpr-q-and-r (Thứ tự của các số hữu tỉ và của các số thực)
Các thứ tự $(\mathbb{Q}, <)$ và $(\mathbb{R}, <)$ tương đương sơ cấp, và chúng không đẳng cấu. Với giả thuyết continuum, các siêu lũy thừa của chúng trên $\mathbb{N}$ đẳng cấu với nhau. Tương tự, trường $\overline{\mathbb{Q}}$ các số đại số và trường $\mathbb{C}$ có các siêu lũy thừa đẳng cấu. Trong trường hợp này ta không cần giả thuyết: cả hai siêu lũy thừa đều là trường đóng đại số có đặc số 0 và có cỡ $2^{\aleph_0}$, nên @prop:mstr-spectra áp dụng được.
:::

## Không có giả thuyết continuum

::: theorem thm:ulpr-keisler-shelah (Keisler và Shelah) {lean="none: định lý được phát biểu mà không chứng minh, và Mathlib không có định lý này"}
Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các $\mathcal{L}$-cấu trúc. Khi đó $\mathfrak{M} \equiv \mathfrak{N}$ khi và chỉ khi có một tập $I$ và một siêu lọc $U$ trên $I$ sao cho $\mathfrak{M}^I / U \cong \mathfrak{N}^I / U$.
:::

Ta đã chứng minh một chiều ở đầu mục này, và ta không chứng minh chiều còn lại. H. Jerome Keisler chứng minh chiều ấy với giả thuyết continuum suy rộng [@keisler1961], và Saharon Shelah chứng minh chiều ấy mà không cần giả thuyết nào [@shelah1971]. Nếu cả hai cấu trúc có nhiều nhất $\kappa$ phần tử, với một $\kappa$ vô hạn, thì tập $I$ của Shelah có $2^\kappa$ phần tử [@keisler2010, Định lý 10.7]. Bài tổng quan ấy nói thêm rằng tập chỉ số $\mathbb{N}$ không phải lúc nào cũng đủ: ZFC không chứng minh được rằng hai cấu trúc đếm được tương đương sơ cấp có các siêu lũy thừa đẳng cấu trên một tập đếm được.

Định lý mô tả quan hệ tương đương sơ cấp mà không dùng công thức, bằng một cách xây dựng đại số và bằng quan hệ đẳng cấu. Cùng với @thm:ulpr-elementary-class, định lý này cho một mô tả đại số của các lớp tiên đề hóa được. Đó là các lớp đóng đối với siêu tích và đối với quan hệ đẳng cấu, và có phần bù đóng đối với siêu lũy thừa.

::: check chk:ulpr-isomorphic
1. Cho $\mathfrak{M} \equiv \mathfrak{N}$ là các cấu trúc đếm được. Giả thuyết continuum có kéo theo $\mathfrak{M} \cong \mathfrak{N}$ không?
2. Vì sao miền xác định của ánh xạ $f_\alpha$ đếm được với mỗi $\alpha < \omega_1$?
3. Vì sao trong mỗi bước, chứng minh xử lý cả $n_\alpha$, mà không chỉ xử lý $m_\alpha$?
:::
