---
title: "Các tích phân đầu giao hoán Poisson"
source: content/C8-classical-mechanics/10-liouville-arnold/01-larn-opening.md
source_hash: "6b2a5e38"
translator: agent
reviewed_by: ""
---

Một tích phân đầu bớt đi một chiều: chuyển động ở lại trên một tập mức. Với một bậc tự do điều này là đủ, vì các tập mức của $H$ là các đường cong. Với $n$ bậc tự do không gian pha có số chiều $2n$. Có vẻ như ta cần $2n - 1$ tích phân đầu để tìm các quỹ đạo. Thật ra $n$ tích phân là đủ, nếu các móc Poisson của chúng bằng không.

## Hai định nghĩa

Trong chương này $(N, \omega)$ là một đa tạp symplectic có số chiều $2n$, chẳng hạn $T^*Q$, và mọi hàm đều trơn.

::: definition def:larn-involution (Giao hoán Poisson) {lean="none: math3-lean có định nghĩa này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Các hàm trơn $F_1, \dots, F_n$ trên $N$ là **các tích phân đầu giao hoán Poisson** của hàm Hamilton $H$ nếu
$$ \{F_i, H\} = 0 \quad\text{và}\quad \{F_i, F_j\} = 0 \qquad \text{với mọi } i, j . $$ {#eq:larn-involution}
:::

Điều kiện thứ nhất nói rằng mỗi $F_i$ là một [[first-integral|tích phân đầu]] (@prop:cano-first-integral). Điều kiện thứ hai nói rằng mỗi $F_i$ không đổi dọc theo dòng của mỗi $F_j$. Ta có thể lấy $F_1 = H$, và khi đó điều kiện thứ nhất là một phần của điều kiện thứ hai.

::: definition def:larn-integrable (Hệ khả tích) {lean="none: math3-lean có định nghĩa này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Hệ $(N, \omega, H)$ là một **hệ khả tích Liouville** nếu $H$ có $n$ tích phân đầu giao hoán Poisson $F_1, \dots, F_n$, với $2n = \dim N$, sao cho tập các điểm mà tại đó $dF_1, \dots, dF_n$ phụ thuộc tuyến tính có độ đo không.
:::

Độ đo không có nghĩa là độ đo không trong mỗi bản đồ, và điều này không phụ thuộc vào các bản đồ (@prop:pou-measure-zero-invariant). Ta gọi một điểm là chính quy nếu $dF_1, \dots, dF_n$ độc lập tại đó. Các điểm chính quy tạo thành một tập mở, và theo định nghĩa tập này trù mật. Tại một điểm chính quy, $n$ là số lớn nhất có thể của các hàm độc lập giao hoán Poisson, như ta sẽ thấy trong @prop:larn-lagrangian. Vậy định nghĩa đòi hỏi nhiều nhất có thể.

::: pitfall pit:larn-integrable (Những gì định nghĩa không đòi hỏi)
- Nó không đòi hỏi các tích phân đầu độc lập ở mọi nơi. Tại một điểm cân bằng của con lắc $dH = 0$, và con lắc vẫn khả tích.
- Các hàm độc lập là chưa đủ. Các tọa độ $q^1$ và $p_1$ độc lập, nhưng $\{q^1, p_1\} = 1$.
- Gần một điểm có $dH \ne 0$ luôn có các tọa độ chính tắc với $p_1 = H$, và $p_1, \dots, p_n$ giao hoán Poisson [@arnold1989, §43]. Định nghĩa đòi hỏi các hàm trên toàn bộ $N$. Đó là một tính chất của cả hệ.
:::

## Các ví dụ

::: example ex:larn-one-degree (Một bậc tự do)
Cho $n = 1$ và $F_1 = H$. Hệ khả tích khi và chỉ khi các điểm tới hạn của $H$ có độ đo không. Với $H = \frac12p^2 - \cos q$ các điểm tới hạn là $(\pi m, 0)$ với $m \in \mathbb{Z}$, nên con lắc khả tích.
:::

::: example ex:larn-free (Hạt tự do)
Trên $T^*\mathbb{R}^n$ cho $H = \lvert p \rvert^2/(2m)$ và $F_i = p_i$. Mọi móc đều bằng không, và $dp_1, \dots, dp_n$ độc lập ở mọi nơi. Các tập mức $p = \text{const}$ là các bản sao của $\mathbb{R}^n$. Chúng không compact, và không chuyển động nào ngoài trạng thái đứng yên quay trở lại.
:::

::: example ex:larn-oscillators (Các dao động tử)
Trên $\mathbb{R}^{2n}$ cho
$$ H = \sum_{i = 1}^nF_i , \qquad F_i = \tfrac12\bigl( p_i^2 + \nu_i^2(q^i)^2 \bigr) , \qquad \nu_i > 0 . $$ {#eq:larn-oscillators}
Mỗi $F_i$ chỉ phụ thuộc vào cặp $(q^i, p_i)$ của riêng nó, nên mọi móc đều bằng không. Các vi phân phụ thuộc đúng ở nơi có một cặp $(q^i, p_i)$ nào đó là $(0, 0)$. Đây là hợp hữu hạn của các không gian con tuyến tính có số chiều $2n - 2$, và hợp này có độ đo không. Trong các tọa độ chuẩn (@thm:sosc-normal-modes) mọi hệ dao động nhỏ quanh một cực tiểu không suy biến có dạng này sau khi tuyến tính hóa.
:::

::: example ex:larn-central (Trường xuyên tâm)
Một điểm có khối lượng $m$ trong mặt phẳng với thế năng $U(r)$, $r > 0$, có các tích phân đầu $H$ và $M = q^1p_2 - q^2p_1$. Trong tọa độ cực
$$ H = \frac1{2m}\Bigl( p_r^2 + \frac{p_\theta^2}{r^2} \Bigr) + U(r) , \qquad M = p_\theta . $$ {#eq:larn-central}
Vì $\theta$ không có mặt trong $H$, $\{M, H\} = 0$. Vì $dM = dp_\theta$, các vi phân phụ thuộc đúng ở nơi $\partial H/\partial p_r = 0$ và $\partial H/\partial r = 0$, tức là $p_r = 0$ và $U_{\mathrm{eff}}'(r) = 0$ với giá trị $M$. Đây là các trạng thái của các quỹ đạo tròn, cùng với các trạng thái nghỉ ở nơi $U' = 0$. Tập $p_r = 0$ có độ đo không, nên hệ khả tích. Trong không gian, $H$, $\lvert\mathbf{M}\rvert^2$ và $M_3$ giao hoán Poisson theo @prop:cano-angular-brackets.
:::

::: example ex:larn-top (Con quay đối xứng)
Con quay đối xứng nặng của @def:rigb-heavy-top có không gian cấu hình $SO(3)$, nên $n = 3$. Các tích phân đầu của nó là $H$, thành phần $M_3$ của mômen động lượng dọc theo trục của vật, và thành phần $M_z$ dọc theo phương thẳng đứng (@prop:rigb-top-integrals). Chúng giao hoán Poisson, và chúng độc lập ngoài một tập có độ đo không. Bạn chứng minh điều này trong @exr:larn-top. Chúng phụ thuộc trên các tiến động đều, và cả tại con quay ngủ của @prop:rigb-sleeping-top. Vật rắn tự do cũng khả tích (@prop:rigb-integrals). Nếu các mômen quán tính chính của nó (@def:rigb-principal-moments) không bằng nhau cả ba, hãy lấy $H$, $\lvert\mathbf{M}\rvert^2$ và $M_z$. Nếu cả ba bằng nhau, hãy lấy $H$, $M_3$ và $M_z$.
:::

Còn con lắc kép thì sao? Với $n = 2$ ta cần thêm một tích phân đầu ngoài $H$. Ở năng lượng thấp chuyển động của nó gần với chuyển động của hai dao động tử. Ở năng lượng cao hơn, các lần chạy của @fig:lagm-chaos cho thấy các chuyển động tách xa nhau nhanh theo hàm mũ, và ta sẽ thấy rằng không chuyển động nào trên các xuyến của chương này làm như vậy. Đây là bằng chứng số, không phải là một chứng minh. Với các tham số gần một trường hợp giới hạn khả tích, Dullin chứng minh bằng phương pháp Melnikov rằng con lắc kép là hỗn loạn [@dullin1994]. Chúng ta không dùng kết quả này.

::: check chk:larn-opening
1. Cho $n = 2$ và $H = \frac12(p_1^2 + p_2^2) + U(q^1)$. Tìm hai tích phân đầu giao hoán Poisson. Khi nào chúng độc lập ngoài một tập có độ đo không?
2. $q^1 + p_2$ và $q^2 + p_1$ có giao hoán Poisson trên $\mathbb{R}^4$ không?
3. Trong @ex:larn-oscillators, dùng $H, F_2, \dots, F_n$ thay cho $F_1, \dots, F_n$. Chúng phụ thuộc ở đâu?
:::
