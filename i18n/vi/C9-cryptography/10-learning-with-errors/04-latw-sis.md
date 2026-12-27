---
title: "Nghiệm nguyên ngắn"
source: content/C9-cryptography/10-learning-with-errors/04-latw-sis.md
source_hash: "6e38e2e8"
translator: agent
reviewed_by: ""
---

Dàn xuyên suốt là tập các điểm nguyên $(x, y)$ với $3x - y \equiv 0 \pmod{11}$. Đó là tập nghiệm của một phương trình tuyến tính theo môđun $11$. Hãy lấy nhiều phương trình hơn và nhiều ẩn hơn, chọn các hệ số một cách ngẫu nhiên, rồi đòi một nghiệm ngắn. Đây là bài toán mà Ajtai dùng để xây dựng nền mật mã dựa trên dàn đầu tiên vào năm 1996, và là bài toán thứ nhất trong hai bài toán trường hợp trung bình của chương này.

## Bài toán

Cố định một số chiều $n$, một môđun $q$, số cột $m$ và một cận $\beta$. Với một ma trận $A$ cỡ $n \times m$ có các phần tử trong $\mathbb{Z}_q = \mathbb{Z}/q\mathbb{Z}$, đặt
$$ \Lambda_q^{\perp}(A) = \{ z \in \mathbb{Z}^m : Az \equiv 0 \pmod q \} . $$ {#eq:latw-perp}

::: definition def:latw-sis (Bài toán SIS)
Trong **bài toán nghiệm nguyên ngắn** $\mathrm{SIS}_{n, q, \beta, m}$, đầu vào là một ma trận $A \in \mathbb{Z}_q^{n \times m}$ có các phần tử độc lập và phân phối đều. Nhiệm vụ là tìm $z \in \mathbb{Z}^m$ với $Az \equiv 0 \pmod q$ và $0 < \lvert z \rvert \le \beta$.
:::

Tập @eq:latw-perp là một nhóm con của $\mathbb{Z}^m$ chứa $q\mathbb{Z}^m$, nên nó là một dàn có hạng đầy đủ trong $\mathbb{R}^m$, và bài toán SIS đòi một vectơ khác 0 ngắn của dàn đó. Theo @prop:fab-index-det, định thức của dàn là chỉ số của nó trong $\mathbb{Z}^m$. Ánh xạ $z \mapsto Az \bmod q$ biến $\mathbb{Z}^m$ lên không gian cột của $A$, với hạt nhân $\Lambda_q^{\perp}(A)$. Vậy nếu các cột của $A$ sinh ra $\mathbb{Z}_q^n$ thì $\det \Lambda_q^{\perp}(A) = q^n$. Với $q$ nguyên tố và $m \ge n$, điều này đúng với mọi ma trận, trừ một phần nhỏ.

Dàn xuyên suốt là $\Lambda_{11}^{\perp}(A)$ với ma trận cỡ $1 \times 2$ là $A = (3, -1)$, tức là $n = 1$, $m = 2$ và $q = 11$. Định thức của dàn là $11 = q^n$, và các vectơ ngắn nhất $\pm(1, 3)$ của dàn là nghiệm của $\mathrm{SIS}_{1, 11, \beta, 2}$ với mọi $\beta \ge \sqrt{10}$.

Hai nhận xét xác định khoảng giá trị của cận. Nếu $\beta \ge q$ thì vectơ $(q, 0, \ldots, 0)$ là một nghiệm với mọi $A$, nên bài toán chỉ đáng quan tâm khi $\beta < q$. Nếu $\beta$ quá nhỏ thì có thể không có nghiệm nào. Một lập luận theo nguyên lý chuồng bồ câu cho biết $\beta$ phải lớn đến đâu.

::: proposition prop:latw-sis-exists (Nghiệm tồn tại)
Nếu $m > n \log_2 q$ thì mọi $A \in \mathbb{Z}_q^{n \times m}$ có một nghiệm $z \in \{-1, 0, 1\}^m$, $z \ne 0$, nên $\mathrm{SIS}_{n, q, \beta, m}$ có nghiệm mỗi khi $\beta \ge \sqrt m$.
:::

::: proof
Có $2^m$ vectơ $x \in \{0, 1\}^m$ và chỉ có $q^n < 2^m$ giá trị của $Ax \bmod q$. Vậy có hai vectơ $x \ne x'$ với $Ax \equiv Ax'$. Khi đó $z = x - x'$ khác 0, có các phần tử trong $\{-1, 0, 1\}$, và thỏa mãn $Az \equiv 0$ và $\lvert z \rvert \le \sqrt m$.
:::

Cận Minkowski @cor:latw-shortest cho một câu trả lời thứ hai, $\lambda_1(\Lambda_q^{\perp}(A)) \le \sqrt m \, q^{n/m}$, và câu trả lời này có ích khi $m$ gần $n$. Không lập luận nào nói cách tìm vectơ ngắn. Chứng minh theo nguyên lý chuồng bồ câu so sánh $2^m$ vectơ, và $m$ lên tới hàng trăm.

::: example ex:latw-sis (Một đầu vào nhỏ)
Lấy $n = 1$, $q = 11$, $m = 4$ và $A = (1, 2, 4, 7)$. Ở đây $m = 4 > \log_2 11 = 3.46$, nên có một nghiệm với các phần tử trong $\{-1, 0, 1\}$. Thật vậy, $4 + 7 = 11$, nên $z = (0, 0, 1, 1)$ là một nghiệm, với $\lvert z \rvert = \sqrt 2$. Tổng của $16$ tập con của $\{1, 2, 4, 7\}$ cho không quá $11$ số dư, và hai tập con $\{4, 7\}$ và $\emptyset$ va chạm tại $0$. Cặp $\{1, 2, 4\}$ và $\{7\}$ cũng va chạm, tại $7$, và cho nghiệm $(1, 1, 1, -1)$ có độ dài $2$.
:::

## Một hàm băm từ SIS

Một nghiệm của SIS là một va chạm của một ánh xạ tuyến tính. Điều đó làm cho SIS trở thành giả thiết an toàn của một hàm băm, mà Ajtai đề xuất cùng với định lý của mình [@ajtai1996].

::: proposition prop:latw-ajtai-hash (Hàm băm của Ajtai)
Cho $m > n \log_2 q$, và với $A \in \mathbb{Z}_q^{n \times m}$, cho $f_A \colon \{0, 1\}^m \to \mathbb{Z}_q^n$ là $f_A(x) = Ax \bmod q$.

(a) $f_A$ nén: hàm có $2^m$ đầu vào và chỉ có $q^n < 2^m$ đầu ra, nên không đơn ánh.

(b) Một va chạm $f_A(x) = f_A(x')$ với $x \ne x'$ cho nghiệm $x - x'$ của $\mathrm{SIS}_{n, q, \sqrt m, m}$.

(c) Ngược lại, một nghiệm $z \in \{-1, 0, 1\}^m$ của $Az \equiv 0$ cho một va chạm của $f_A$.
:::

Chứng minh là @exr:latw-ajtai-hash. Vậy việc tìm va chạm của $f_A$ với một $A$ ngẫu nhiên khó đúng bằng việc giải SIS trên các vectơ có phần tử trong $\{-1, 0, 1\}$. Mục 4.3 của cuốn sách này định nghĩa tính kháng va chạm cho các họ hàm băm. Theo ngôn ngữ của mục đó, (b) nói rằng họ $\{f_A\}$ kháng va chạm nếu $\mathrm{SIS}_{n, q, \sqrt m, m}$ khó. Với $n = 64$, $q = 257$ và $m = 1024$, khóa $A$ có $65536$ phần tử theo môđun $257$, tức là hơn nửa triệu bit, và $f_A$ biến $1024$ bit thành $64$ số theo môđun $257$, khoảng $512$ bit. Hàm này chậm và khóa của nó lớn, nhưng đó là một hàm băm có độ an toàn dựa trên một bài toán dàn.

## Định lý Ajtai

SIS khó đến mức nào? Về nguyên tắc, một đầu vào ngẫu nhiên có thể dễ, như cơ sở ngẫu nhiên của $\mathbb{Z}^n$ trong @pit:latw-hard-instances. Ajtai đã chứng minh rằng điều này không xảy ra: giải SIS trong trường hợp trung bình, với $A$ ngẫu nhiên, khó ít nhất bằng giải một bài toán dàn trên mọi dàn. Các công trình sau đó cải thiện các thừa số, và ta phát biểu định lý theo dạng của Micciancio và Regev, như bài tổng quan của Peikert trình bày [@ajtai1996; @micciancioregev2007; @peikert2016].

::: theorem thm:latw-ajtai (Định lý Ajtai)
Cho $m = m(n)$ bị chặn bởi một đa thức theo $n$, cho $\beta = \beta(n) > 0$, và cho $q \ge \beta \cdot p(n)$ với một đa thức $p$ thích hợp. Giả sử một thuật toán hiệu quả giải được $\mathrm{SIS}_{n, q, \beta, m}$ với một xác suất không phải là không đáng kể, tính trên ma trận ngẫu nhiên $A$ và các đồng xu của chính thuật toán. Khi đó có một thuật toán hiệu quả giải được $\mathrm{GapSVP}_\gamma$ và $\mathrm{SIVP}_\gamma$ trên mọi dàn hạng $n$ với xác suất cao, với hệ số xấp xỉ $\gamma = \beta \cdot p'(n)$, trong đó $p'$ là một đa thức.
:::

Chứng minh dài, và ta chỉ trình bày kế hoạch của nó; @exr:latw-ajtai yêu cầu bạn điền vào các bước. Cho $L$ là một dàn hạng $n$ bất kỳ, và giả sử ta đã có $n$ vectơ độc lập của $L$ có độ dài $r$. Chọn $m$ điểm ngẫu nhiên của $L$ có phân phối là một phân phối Gauss rời rạc rộng, phân phối mà @sec:latw-gaussian định nghĩa. Rút gọn mỗi điểm theo môđun một lưới mịn nằm trong một ô của $L$, và đọc vị trí của điểm trong lưới thành một vectơ trong $\mathbb{Z}_q^n$. $m$ vectơ này là các cột của $A$, và theo bổ đề làm trơn của @sec:latw-gaussian, chúng gần với phân phối đều. Một nghiệm $z$ của SIS với $A$ là một tổ hợp nguyên ngắn của các cột rơi vào một điểm của lưới gần $0$. Cùng tổ hợp đó của các điểm dàn là một vectơ của $L$ ngắn hơn $r$ khoảng $q$ lần, sai khác các thừa số $\beta$ và $\sqrt m$. Lặp lại điều này để thu được $n$ vectơ độc lập ngắn hơn, và lặp lại cả bước đó cho đến khi độ dài đạt tới $\gamma \lambda_n(L)$. Chứng minh định lý Regev trong @sec:latw-worst-case có cùng hình dạng, với thêm một khó khăn.

::: remark rem:latw-sis-attack (Điều định lý nói và không nói)
Định lý là một phép quy dẫn theo nghĩa của @def:secd-reduction. Định lý nói rằng một thuật toán hiệu quả cho SIS ngẫu nhiên cho ta một thuật toán hiệu quả cho các bài toán dàn trong trường hợp xấu nhất. Chưa ai biết một thuật toán hiệu quả cho các bài toán này với $\gamma$ đa thức, và @sec:latw-minkowski đã mô tả các bằng chứng. Định lý không nói cách chọn $n$, $q$ và $m$ cho một mức an toàn cho trước. Để làm việc đó, người thiết kế ước lượng chi phí của các tấn công tốt nhất đã biết, là các tấn công chạy LLL và các biến thể mạnh hơn của nó trực tiếp trên $\Lambda_q^{\perp}(A)$.
:::

Bài toán tổng tập con cho thấy mặt kia. Cho các số nguyên dương $a_1, \ldots, a_m$ và một giá trị đích $s$, tìm $x \in \{0, 1\}^m$ với $\sum_i a_i x_i = s$. Bài toán này trông giống SIS với $n = 1$ và không có môđun. Khi các $a_i$ lớn so với $2^m$, nghiệm là một vectơ ngắn bất thường của một dàn, và LLL tìm được nó, như trong tấn công lên các số dùng một lần ngắn ở @sec:latw-lll. Các hệ mã cái túi của thập niên 1980 đã sụp đổ theo cách này; @exr:latw-subset-sum dựng dàn đó. Định lý Ajtai giải thích sự khác biệt. SIS có số chiều $n$ lớn, và các đầu vào ngẫu nhiên của nó khó ngang các dàn khó nhất hạng $n$. Bài toán tổng tập con có $n = 1$, và các đầu vào khó của nó, nếu có, không có bảo đảm nào như vậy.

::: check chk:latw-sis
1. Tìm một $z \in \{-1, 0, 1\}^3$ khác 0 với $(2, 3, 5) z \equiv 0 \pmod 7$.
2. Vì sao $\beta$ phải nhỏ hơn $q$ thì SIS mới đáng quan tâm?
3. Định thức của $\Lambda_q^{\perp}(A)$ bằng bao nhiêu khi $A$ là ma trận đơn vị cỡ $n \times n$, và dàn đó là dàn nào?
:::
