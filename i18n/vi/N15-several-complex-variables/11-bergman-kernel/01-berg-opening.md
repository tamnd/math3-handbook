---
title: "Hàm nào lớn nhất tại một điểm?"
source: content/N15-several-complex-variables/11-bergman-kernel/01-berg-opening.md
source_hash: "a2b46d33"
translator: agent
reviewed_by: ""
---

Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở và $a \in \Omega$. Ta tìm số
$$ m_\Omega(a) = \sup \Bigl\{ \lvert f(a) \rvert^2 : f \in \mathcal{O}(\Omega) , \ \int_\Omega \lvert f \rvert^2 \, d\lambda \le 1 \Bigr\} . $$ {#eq:berg-largest}
Một hàm chỉnh hình có tích phân nhỏ thì có các giá trị nhỏ: theo @eq:hsev-l2-bound, ta có $\lvert f(a) \rvert^2 \le (\pi \delta^2)^{-n} \int_\Omega \lvert f \rvert^2 \, d\lambda$ nếu đa đĩa tâm $a$ có mọi bán kính bằng $\delta$ là tập con của $\Omega$. Vậy $m_\Omega(a)$ hữu hạn.

## Đĩa đơn vị

Cho $f(z) = \sum_{k \ge 0} c_k z^k$ trên đĩa đơn vị $\Delta$. Trong tọa độ cực, ta thấy các lũy thừa trực giao với nhau, và
$$ \int_\Delta \lvert z^k \rvert^2 \, d\lambda = 2\pi \int_0^1 \varrho^{2k+1} \, d\varrho = \frac{\pi}{k+1} , \qquad \int_\Delta \lvert f \rvert^2 \, d\lambda = \pi \sum_{k=0}^\infty \frac{\lvert c_k \rvert^2}{k+1} . $$ {#eq:berg-disc-norm}
Mục 11.3 chứng minh công thức thứ hai cho các miền tổng quát hơn. Tại điểm 0, ta có $\lvert f(0) \rvert^2 = \lvert c_0 \rvert^2$, và số này không vượt quá $\frac1\pi$ lần tích phân. Hàm hằng là tốt nhất, và $m_\Delta(0) = \frac1\pi = 0.3183$.

Tại một điểm $a \in \Delta$, mọi hệ số đều tham gia. Theo bất đẳng thức Cauchy-Schwarz,
$$ \lvert f(a) \rvert^2 = \Bigl\lvert \sum_k \frac{c_k}{\sqrt{k+1}} \cdot \sqrt{k+1} \, a^k \Bigr\rvert^2 \le \frac1\pi \int_\Delta \lvert f \rvert^2 \, d\lambda \cdot \sum_k (k+1) \lvert a \rvert^{2k} = \frac{1}{\pi (1 - \lvert a \rvert^2)^2} \int_\Delta \lvert f \rvert^2 \, d\lambda . $$
Đẳng thức xảy ra nếu $c_k$ là một bội của $(k+1) \bar a^k$, tức là nếu $f$ là một bội của $(1 - \bar a z)^{-2}$. Vậy
$$ m_\Delta(a) = \frac{1}{\pi (1 - \lvert a \rvert^2)^2} . $$ {#eq:berg-disc-largest}
Với $a = \frac12$, số này là $0.5659$. Số này dần tới vô cùng khi $a$ dần tới biên. Ở gần biên, hàm dễ có tích phân toàn phần nhỏ, vì các giá trị lớn của hàm chỉ cần một tập nhỏ.

## Ánh xạ làm số này thay đổi bởi một thừa số

Cho $F \colon \Omega \to \Omega'$ là một ánh xạ song chỉnh hình giữa hai tập mở của $\mathbb{C}$. Nếu $g$ chỉnh hình trên $\Omega'$ thì $f = (g \circ F) \cdot F'$ chỉnh hình trên $\Omega$. Phép thế $w = F(z)$ có định thức Jacobi thực $\lvert F' \rvert^2$, nên
$$ \int_\Omega \lvert g(F(z)) \rvert^2 \lvert F'(z) \rvert^2 \, d\lambda(z) = \int_{\Omega'} \lvert g(w) \rvert^2 \, d\lambda(w) . $$
Mỗi hàm $f$ có được từ đúng một hàm $g$. Do đó
$$ m_\Omega(a) = \lvert F'(a) \rvert^2 \, m_{\Omega'}(F(a)) . $$ {#eq:berg-largest-map}
Chẳng hạn, ánh xạ $F(z) = z / R$ biến đĩa bán kính $R$ lên $\Delta$, và số tại tâm là $\frac{1}{\pi R^2}$. Đĩa lớn hơn có số nhỏ hơn, vì tích phân của hàm được tính trên một tập lớn hơn.

Quy tắc này cho ta lại kết quả đối với đĩa. Tự đẳng cấu $F(z) = (a - z) / (1 - \bar a z)$ của $\Delta$ đưa $a$ về 0, và $\lvert F'(a) \rvert = (1 - \lvert a \rvert^2)^{-1}$. Vậy $m_\Delta(a) = \lvert F'(a) \rvert^2 \cdot \frac1\pi$, và đó là @eq:berg-disc-largest.

## Hai biến

Trong $\mathbb{C}^2$, ta so sánh hình cầu $B_2$ và song đĩa $\Delta^2$. Tại điểm 0, hàm hằng là tốt nhất trong cả hai trường hợp, theo công thức giá trị trung bình @eq:hsev-mean. Các thể tích là $\frac{\pi^2}{2}$ và $\pi^2$, nên
$$ m_{B_2}(0) = \frac{2}{\pi^2} = 0.2026 , \qquad m_{\Delta^2}(0) = \frac{1}{\pi^2} = 0.1013 . $$ {#eq:berg-two-centers}
Hai số khác nhau chưa chứng tỏ rằng hai miền không song chỉnh hình với nhau, vì qua một ánh xạ, số này được nhân với thừa số Jacobi của ánh xạ đó. Nhưng ta có thể lập các biểu thức theo $m_\Omega$ và các đạo hàm của $m_\Omega$ mà trong đó thừa số này triệt tiêu. Trong Mục 11.4, một biểu thức như vậy có giá trị $\frac{9\pi^2}{2}$ tại mỗi điểm của hình cầu và giá trị $4 \pi^2$ tại mỗi điểm của song đĩa. Kết quả này chứng minh lại rằng không có ánh xạ song chỉnh hình nào giữa hai miền (@thm:hsev-poincare), và chứng minh này không dùng các ánh xạ tuyến tính.

Các số $m_\Omega(a)$ với mọi $a$ đều có được từ một hàm $K_\Omega(z, w)$ của hai điểm. Ta xây dựng hàm này trong mục tiếp theo. Các Mục 11.3 đến 11.5 tính hàm này, dựng một mêtric từ hàm này và tìm độ tăng của hàm này ở biên. Dạng Levi xuất hiện trong Mục 11.5, và dẫn ta đến việc nghiên cứu chính biên trong các Mục 11.6 đến 11.9.

::: check chk:berg-opening
1. Ánh xạ $F(z) = \frac{z - i}{z + i}$ biến nửa mặt phẳng trên $H = \{ \operatorname{Im} z > 0 \}$ lên $\Delta$. Tìm $m_H(i)$.
2. Cho $\Omega \subseteq \Omega'$ là các tập mở và $a \in \Omega$. Trong hai số $m_\Omega(a)$ và $m_{\Omega'}(a)$, số nào lớn hơn, hay hai số bằng nhau? Nêu lý do.
3. Những hàm $f$ nào thỏa mãn $\int_\Delta \lvert f \rvert^2 \, d\lambda \le 1$ là tốt nhất tại $a = 0$? Nêu tất cả các hàm đó.
:::
