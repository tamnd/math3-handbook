---
title: "Học với lỗi"
source: content/C9-cryptography/10-learning-with-errors/05-latw-lwe.md
source_hash: "63dadcaa"
translator: agent
reviewed_by: ""
---

Giải một hệ phương trình tuyến tính theo môđun một số nguyên tố là việc dễ: phép khử Gauss làm được trong thời gian đa thức. Hãy cộng thêm một lỗi ngẫu nhiên nhỏ vào mỗi vế phải, và không ai còn biết cách giải hệ nữa. Regev định nghĩa bài toán này vào năm 2005 và chứng minh rằng nó khó dưới một giả thiết về dàn [@regev2009]. Đây là bài toán nằm dưới gần như toàn bộ mật mã dựa trên dàn đang được dùng. Mục này định nghĩa bài toán, chứng minh rằng dạng tìm kiếm và dạng quyết định của nó tương đương, và nối nó với các dàn.

## Bài toán

Cố định một số chiều $n$, một môđun $q$, số mẫu $m$ và một phân phối $\chi$ trên $\mathbb{Z}$ cho các giá trị nhỏ với xác suất cao. Trong mục này các vectơ là hàng, như trong phần còn lại của chương, và $A$ là một ma trận cỡ $n \times m$ có các cột là các mẫu.

::: definition def:latw-lwe (Học với lỗi)
Cho $s \in \mathbb{Z}_q^n$ có phân phối đều, cho $A \in \mathbb{Z}_q^{n \times m}$ có phân phối đều, và cho $e \in \mathbb{Z}^m$ có các phần tử độc lập với phân phối $\chi$. Đặt
$$ b = sA + e \bmod q . $$ {#eq:latw-lwe}
Trong bài toán tìm kiếm của **học với lỗi**, $\mathrm{LWE}_{n, q, \chi, m}$, đầu vào là $(A, b)$ và nhiệm vụ là tìm $s$. Trong bài toán quyết định, đầu vào là $(A, b)$ hoặc $(A, u)$ với $u \in \mathbb{Z}_q^m$ phân phối đều, mỗi trường hợp với xác suất $\frac12$, và nhiệm vụ là nói đó là trường hợp nào.
:::

Mỗi cột $a_j$ của $A$ cùng với phần tử $b_j$ của $b$ tạo thành một mẫu $(a_j, b_j)$, tức là một phương trình tuyến tính xấp xỉ $\langle s, a_j \rangle \approx b_j$ theo môđun $q$. Trong lựa chọn của Regev, $\chi$ là một phân phối chuẩn có độ rộng khoảng $\alpha q$ được làm tròn về các số nguyên (Mục 10.8 cho phân phối này một cách chính xác), với $\alpha$ nhỏ và $\alpha q > 2\sqrt n$. Trong các đầu vào đồ chơi của ta, $\chi$ là phân phối đều trên $\{-1, 0, 1\}$. Một thuật toán cho bài toán quyết định LWE là một bộ phân biệt theo nghĩa của @def:secd-distinguisher, và lợi thế của nó là $\lvert \Pr[\mathcal{D}(A, b) = 1] - \Pr[\mathcal{D}(A, u) = 1] \rvert$.

Khi không có lỗi, $n$ mẫu với các cột độc lập cho ta $s$ bằng phép khử Gauss. Khi có lỗi, phép khử thất bại. Để giải tìm $s$, phép khử tổ hợp các mẫu với các hệ số là những phần tử tùy ý của $\mathbb{Z}_q$, và khi đó cùng tổ hợp đó của các lỗi bị trải ra trên toàn bộ $\mathbb{Z}_q$.

::: example ex:latw-lwe-small (Một đầu vào rất nhỏ)
Lấy $n = 2$, $q = 11$, $m = 5$ và bí mật $s = (4, 9)$. Cho các cột của $A$ là $(5, 1)$, $(2, 8)$, $(6, 1)$, $(10, 5)$, $(0, 9)$, và cho các lỗi là $e = (-1, 1, -1, -1, -1)$. Khi đó $sA = (7, 3, 0, 8, 4)$ và $b = (6, 4, 10, 7, 3)$.

Phép khử Gauss trên hai mẫu đầu tiên giải hệ $5 s_1 + s_2 = 6$ và $2 s_1 + 8 s_2 = 4$ theo môđun $11$, và trả về $(0, 6)$. Kết quả này sai. Với mẫu thứ ba, nó dự đoán $6$, nhưng $b_3 = 10$.

Chỉ có $q^n = 121$ ứng viên, nên ta có thể thử hết. Với mỗi ứng viên $s'$, tính $b - s'A$, với các phần tử lấy trong $\{-5, \ldots, 5\}$. Chỉ có $s' = (4, 9)$ làm cho cả năm phần tử nằm trong $\{-1, 0, 1\}$. Một ứng viên sai qua được mỗi mẫu với xác suất $\frac{3}{11}$, nên trung bình có khoảng $120 \cdot (\frac{3}{11})^5 = 0.18$ ứng viên sai qua được cả năm mẫu. Với $n = 500$, việc tìm trên $q^n$ ứng viên là vô vọng.
:::

@fig:latw-lwe minh họa trường hợp $n = 1$. Các mẫu $(a, b)$ với $b = sa + e$ nằm gần các đường thẳng $b = sa - kq$, và mắt thường nhìn thấy bí mật. Trong số chiều $n$, các mẫu nằm gần một họ siêu phẳng trong $\mathbb{Z}_q^{n+1}$, và mắt thường không thấy gì.

::: figure fig:latw-lwe {fig=c9-latw-lwe width=0.86}
Bên trái: 300 mẫu $(a, b)$ của LWE với $n = 1$, $q = 97$, bí mật $s = 3$ và các lỗi chuẩn đã làm tròn có độ lệch chuẩn $3$. Các mẫu nằm trong ba dải gần các đường thẳng $b = 3a - 97k$. Bên phải: 300 cặp phân phối đều. Trong số chiều $1$, hai hình khác nhau ngay khi nhìn qua, còn với $n$ cỡ hàng trăm thì không thuật toán nào đã biết phân biệt được chúng.
:::

## Tìm kiếm và quyết định

Một hệ mã cần bài toán quyết định: một bản mã phải trông như phân phối đều, chứ không chỉ che giấu $s$. Hai bài toán tương đương khi $q$ là một số nguyên tố có cỡ đa thức. Một chiều là dễ: khi có $s$, ta kiểm tra được $b - sA$ có nhỏ hay không. Chiều kia kiểm tra các phỏng đoán về $s$, mỗi lần một tọa độ.

Ta dùng một nguồn mẫu: thuật toán tìm kiếm có thể đòi các mẫu mới $(a, \langle s, a \rangle + e)$ với cùng bí mật $s$, bao nhiêu tùy ý. Một thuật toán quyết định $\mathcal{D}$ đọc $m$ mẫu, mà ta viết thành $(A, b)$.

::: theorem thm:latw-search-decision (Bài toán tìm kiếm quy về bài toán quyết định)
Cho $q$ là một số nguyên tố, và cho $\mathcal{D}$ phân biệt $(A, sA + e)$ với $(A, u)$ với lợi thế $\varepsilon$, trong đó $s$, $A$, $e$ và $u$ như trong @def:latw-lwe. Cho $\delta > 0$. Khi đó có một thuật toán tìm được $s$ với xác suất ít nhất là $1 - \delta$, dùng $(nq + 1) N$ lần chạy $\mathcal{D}$ và $nqNm$ mẫu, trong đó $N = \lceil 32 \ln(2(nq+1)/\delta) / \varepsilon^2 \rceil$, cùng với một lượng công việc khác đa thức theo $n$, $q$, $m$ và $N$.
:::

::: proof
Cố định một tọa độ, chẳng hạn tọa độ thứ nhất, và một phỏng đoán $g \in \mathbb{Z}_q$ cho $s_1$. Biến mỗi mẫu mới $(a, b)$ thành
$$ (a', b') = \bigl( a + r e_1,\ b + rg + \langle t, a + r e_1 \rangle \bigr) , $$
trong đó $r \in \mathbb{Z}_q$ có phân phối đều và được rút mới cho mỗi mẫu, $e_1 = (1, 0, \ldots, 0)$, và $t \in \mathbb{Z}_q^n$ có phân phối đều và được rút mới cho mỗi lô $m$ mẫu. Vectơ $a'$ có phân phối đều, vì $a$ có phân phối đều.

Nếu $g = s_1$ thì $b + rg = \langle s, a \rangle + r s_1 + e = \langle s, a' \rangle + e$, nên $b' = \langle s + t, a' \rangle + e$. Một lô $m$ mẫu như vậy có đúng phân phối của $(A, s'A + e)$ với bí mật phân phối đều $s' = s + t$.

Nếu $g \ne s_1$ thì $b' = \langle s + t, a' \rangle + e + r(g - s_1)$. Vì $q$ nguyên tố, $g - s_1$ khả nghịch, nên $r(g - s_1)$ có phân phối đều trên $\mathbb{Z}_q$. Khi đã biết $a'$, số $r$ vẫn có phân phối đều, vì $a$ có phân phối đều và $a = a' - r e_1$. Vậy $b'$ có phân phối đều và độc lập với $a'$, và một lô có phân phối của $(A, u)$.

Gọi $p_1$ và $p_0$ là xác suất để $\mathcal{D}$ trả lời $1$ trên $(A, sA + e)$ và trên $(A, u)$, nên $\lvert p_1 - p_0 \rvert = \varepsilon$. Với mỗi phỏng đoán $g$, chạy $\mathcal{D}$ trên $N$ lô đã biến đổi và gọi $\hat p_g$ là tỉ lệ các câu trả lời $1$. Chạy thêm $\mathcal{D}$ trên $N$ lô phân phối đều do ta tự tạo, và gọi $\hat p$ là tỉ lệ các câu trả lời $1$. Các giá trị trung bình thật là $p_1$ với phỏng đoán đúng, $p_0$ với một phỏng đoán sai, và $p_0$ với $\hat p$. Theo @thm:hoeffding, mỗi tỉ lệ trong $q + 1$ tỉ lệ này cách giá trị trung bình của nó không quá $\varepsilon/8$, trừ khi xảy ra một biến cố có xác suất $2 \exp(-2N \varepsilon^2/64) \le \delta/(nq + 1)$.

Chọn phỏng đoán $g$ với $\lvert \hat p_g - \hat p \rvert > \varepsilon/2$. Khi mọi tỉ lệ đều cách giá trị trung bình của chúng không quá $\varepsilon/8$, phỏng đoán đúng có $\lvert \hat p_g - \hat p \rvert \ge \varepsilon - \varepsilon/4$, và mỗi phỏng đoán sai có $\lvert \hat p_g - \hat p \rvert \le \varepsilon/4$, nên đúng một phỏng đoán qua được và đó là phỏng đoán đúng. Làm như vậy với mỗi tọa độ trong $n$ tọa độ, với $e_i$ thay cho $e_1$. Một ước lượng $\hat p$ dùng chung cho mọi tọa độ, nên có $nq + 1$ ước lượng, và theo @thm:union-bound, tất cả các ước lượng cách giá trị trung bình không quá $\varepsilon/8$, trừ khi xảy ra một biến cố có xác suất không quá $\delta$.
:::

Chứng minh cần $q$ nguyên tố cho trường hợp $g \ne s_1$, và cần $q$ nhỏ vì nó thử cả $q$ phỏng đoán. Có thể nới lỏng cả hai điều kiện [@peikert2016]. Nếu $\varepsilon$ không phải là không đáng kể và $q$ đa thức theo $n$, cả thuật toán là hiệu quả. @exr:latw-search-decision đếm chi phí của nó trong một trường hợp cụ thể.

## Bí mật có thể ngắn

Trong định nghĩa của Regev, bí mật có phân phối đều. Nhưng bí mật cũng có thể được rút từ phân phối lỗi $\chi$, và dạng này làm cho nhiều lược đồ nhỏ đi.

::: proposition prop:latw-normal-form (Bí mật ngắn)
Cho $(A, b)$ là $n + m$ mẫu của LWE, tách thành $A = (A_1 \mid A_2)$ và $b = (b_1, b_2)$ với $A_1$ có cỡ $n \times n$ và khả nghịch theo môđun $q$. Đặt $A' = -A_1^{-1} A_2$ và $b' = b_1 A' + b_2$. Khi đó $b' = e_1 A' + e_2 \bmod q$, trong đó $e = (e_1, e_2)$ là các lỗi. Vậy $(A', b')$ là một đầu vào của LWE với bí mật $e_1$, có các phần tử với phân phối $\chi$, và $A'$ có phân phối đều. Nếu $b$ có phân phối đều thì $b'$ có phân phối đều.
:::

Chứng minh là @exr:latw-normal-form. Một ma trận ngẫu nhiên cỡ $n \times n$ theo môđun một số nguyên tố $q$ khả nghịch với xác suất $\prod_{i=1}^{n} (1 - q^{-i}) > 1 - 1/(q-1)$, nên chỉ cần thêm vài mẫu là luôn có một $A_1$ thích hợp.

## LWE như một bài toán dàn

Dàn nằm ở đâu? Đặt
$$ \Lambda_q(A) = \{ y \in \mathbb{Z}^m : y \equiv sA \pmod q \text{ với một } s \in \mathbb{Z}^n \} . $$ {#eq:latw-primal}
Tập này chứa $q\mathbb{Z}^m$, nên nó là một dàn có hạng đầy đủ, và nó được sinh bởi các hàng của $A$ cùng với $q\mathbb{Z}^m$.

::: proposition prop:latw-primal (Dàn của LWE)
Cho $q$ là một số nguyên tố và cho $A \in \mathbb{Z}_q^{n \times m}$ có hạng $n$, với $m \ge n$.

(a) $\det \Lambda_q(A) = q^{m-n}$.

(b) $\Lambda_q(A)^* = \frac{1}{q} \Lambda_q^{\perp}(A)$.

(c) Cho $b = sA + e \bmod q$, xem như một vectơ của $\mathbb{Z}^m$. Khi đó $\operatorname{dist}(b, \Lambda_q(A)) \le \lvert e \rvert$. Nếu $\lvert e \rvert < \lambda_1(\Lambda_q(A))/2$ thì điểm của $\Lambda_q(A)$ gần $b$ nhất là $y = b - e$, và $s$ suy ra từ $y \equiv sA$ bằng phép khử Gauss.
:::

Chứng minh là @exr:latw-primal. Phần (c) nói rằng bài toán tìm kiếm LWE là một đầu vào của $\mathrm{BDD}$ trên một dàn ngẫu nhiên có dạng $\Lambda_q(A)$. Cận Minkowski @cor:latw-shortest cho $\lambda_1(\Lambda_q(A)) \le \sqrt m \, q^{1 - n/m}$, và với $A$ ngẫu nhiên, giá trị này gần $\sqrt{m/(2\pi e)}\, q^{1 - n/m}$, như thể tích của một hình cầu dự đoán, còn lỗi có độ dài khoảng $\sqrt m$ lần độ lệch chuẩn của nó. Vậy với các tham số thích hợp, lỗi nhỏ hơn hẳn $\lambda_1/2$, và điểm gần nhất là duy nhất. Dàn xuyên suốt là một ví dụ: nó là $\Lambda_{11}^{\perp}((3, -1))$, và theo (b), đối ngẫu của nó là $\frac{1}{11} \Lambda_{11}((3, -1))$, chính là mô tả của $L^*$ trong @ex:latw-dual.

Phần (b) cho một tấn công thứ hai, lên bài toán quyết định. Cho $z \ne 0$ là một vectơ ngắn của $\Lambda_q^{\perp}(A)$. Khi đó
$$ \langle b, z \rangle = s A z^{T} + \langle e, z \rangle \equiv \langle e, z \rangle \pmod q , $$
và số này nhỏ khi $\lvert z \rvert \lvert e \rvert$ nhỏ so với $q$. Với $u$ phân phối đều, số $\langle u, z \rangle \bmod q$ có phân phối đều. Vậy một vectơ ngắn của $\Lambda_q^{\perp}(A)$, tức là một nghiệm của SIS, phân biệt được LWE với phân phối đều. Cả hai tấn công đều quy về việc tìm các vectơ ngắn trong một dàn có số chiều khoảng $m$, và các thuật toán tốt nhất đã biết cho việc đó tốn thời gian hàm mũ theo $n$.

::: pitfall pit:latw-lwe-errors (Các lỗi không được quá nhỏ hay quá đều đặn)
Nếu các lỗi chỉ nhận các giá trị $-1$, $0$ và $1$, mỗi mẫu cho một phương trình bậc ba $(b_j - \langle s, a_j \rangle + 1)(b_j - \langle s, a_j \rangle)(b_j - \langle s, a_j \rangle - 1) \equiv 0$ theo ẩn $s$. Xem mỗi đơn thức bậc không quá $3$ của các phần tử của $s$ như một ẩn mới. Khi có nhiều mẫu hơn số đơn thức, khoảng $n^3/6$, hệ trở thành tuyến tính, và phép khử Gauss nói chung giải được nó. Các đầu vào đồ chơi của ta dùng những lỗi như vậy và ít mẫu, điều này không sao với các ví dụ nhưng không ổn với một hệ mã. Chứng minh của Regev đòi các lỗi Gauss có độ rộng $\alpha q > 2\sqrt n$, và các lược đồ đang được dùng làm theo điều đó.
:::

::: check chk:latw-lwe
1. Với $q = 11$ và $s = (4, 9)$, mẫu có cột $(3, 3)$ và lỗi $1$ cho giá trị $b$ nào?
2. Vì sao chứng minh của @thm:latw-search-decision cộng thêm độ dời ngẫu nhiên $t$ vào bí mật?
3. Chỉ ra rằng mọi $y \in \Lambda_q(A)$ trực giao theo môđun $q$ với mọi $z \in \Lambda_q^{\perp}(A)$.
:::
