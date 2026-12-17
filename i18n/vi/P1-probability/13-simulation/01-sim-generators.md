---
title: Số giả ngẫu nhiên
source: content/P1-probability/13-simulation/01-sim-generators.md
source_hash: "3b4ab6c1"
translator: agent
reviewed_by: ""
---

Mỗi phương pháp trong chương này đều bắt đầu từ một nguồn cung cấp các số đều. Máy tính làm theo một chương trình, và một chương trình cho cùng một đầu ra với cùng một đầu vào. Vậy máy tính không thể tung đồng xu. Điều nó có thể làm là tính một dãy số dài vượt qua được các phép kiểm định mà ta nghĩ ra cho các số đều độc lập. Mục này nói một bộ sinh như vậy là gì, nó không phải là gì, và Go cung cấp một bộ sinh như thế nào.

## Bộ sinh

::: definition def:pseudorandom-generator (Bộ sinh số giả ngẫu nhiên)
Một **bộ sinh số giả ngẫu nhiên** gồm một tập hữu hạn $\Sigma$ các trạng thái, một ánh xạ $f : \Sigma \to \Sigma$, gọi là bước, và một ánh xạ $g : \Sigma \to [0, 1)$, gọi là đầu ra. Từ một trạng thái $s_0$, gọi là hạt giống, nó tính các trạng thái $s_{k+1} = f(s_k)$ và trả về các số $u_k = g(s_k)$ với $k = 1, 2, \dots$.
:::

Định nghĩa này không chứa xác suất nào. Các số $u_1, u_2, \dots$ là một dãy cố định, được xác định bởi hạt giống. Một bộ sinh là tốt khi dãy đó hành xử như một mẫu các biến đều độc lập đối với những câu hỏi mà ta đặt ra. Không có định lý nào nói rằng một bộ sinh cho trước là tốt theo nghĩa này. Có những định lý nói rằng một số bộ sinh là tồi, và @sec:sim-testing chứng minh một định lý như vậy.

Tập hữu hạn $\Sigma$ có một hệ quả đầu tiên.

::: proposition prop:sim-period (Mọi bộ sinh đều lặp lại)
Cho một bộ sinh có $|\Sigma| = N$ trạng thái. Khi đó với mỗi hạt giống có các số nguyên $0 \le \mu < \mu + \lambda \le N$ sao cho $s_{k + \lambda} = s_k$ với mọi $k \ge \mu$. Vậy đầu ra tuần hoàn kể từ thời điểm $\mu$, với chu kỳ $\lambda \le N$.
:::

::: proof
$N + 1$ trạng thái $s_0, s_1, \dots, s_N$ nằm trong một tập có $N$ phần tử, nên theo nguyên lý chuồng bồ câu có hai trạng thái bằng nhau: $s_\mu = s_{\mu + \lambda}$ với một $\mu \ge 0$ và một $\lambda \ge 1$ nào đó thỏa $\mu + \lambda \le N$. Bước là một ánh xạ, nên $s_{\mu + 1} = f(s_\mu) = f(s_{\mu + \lambda}) = s_{\mu + \lambda + 1}$, và theo quy nạp $s_{k + \lambda} = s_k$ với mọi $k \ge \mu$. Các đầu ra $u_k = g(s_k)$ lặp lại theo cùng cách đó.
:::

::: lean prop:sim-period
:::

Số $\lambda$ nhỏ nhất như vậy là [chu kỳ]{.idx} của bộ sinh từ hạt giống đó. Một mô phỏng dùng nhiều số hơn chu kỳ sẽ dùng cùng các số hai lần, và khi đó các khoảng sai số của nó là sai. Một bộ sinh tốt có chu kỳ vượt xa mọi nhu cầu sử dụng: các bộ sinh của Go dưới đây có chu kỳ $2^{128}$ hoặc lớn hơn.

## Bộ sinh đồng dư tuyến tính

Các bộ sinh đầu tiên trên máy tính điện tử là phương pháp bình phương giữa của John von Neumann và các bộ sinh đồng dư tuyến tính của Derrick Lehmer (1949) [@vonneumann1951; @lehmer1951]. Loại thứ hai là mô hình cho nhiều bộ sinh về sau. Cố định một môđun $m$, một hệ số nhân $a$ và một số gia $c$, và đặt
$$ x_{k+1} = (a x_k + c) \bmod m , \qquad u_k = \frac{x_k}{m} . $$ {#eq:sim-lcg}
Trạng thái là số nguyên $x_k \in \{0, 1, \dots, m - 1\}$, nên chu kỳ không quá $m$.

Các bộ sinh đồng dư tuyến tính có một vấn đề sâu hơn. Các đầu ra liên tiếp bị ràng buộc bởi một hệ thức tuyến tính, nên các điểm $(u_k, u_{k+1}, u_{k+2})$ nằm trên một số ít mặt phẳng. George Marsaglia chứng minh điều này năm 1968 [@marsaglia1968]. Với bộ sinh RANDU, mà các máy tính IBM dùng trong những năm 1960, chỉ có 15 mặt phẳng. @sec:sim-testing chứng minh điều này và cho thấy các mặt phẳng đó.

## Các bộ sinh của Go

Gói `math/rand/v2` của Go, ra đời năm 2024, cung cấp hai bộ sinh. Cả hai đều thỏa mãn @def:pseudorandom-generator.

- `PCG` có trạng thái 128 bit và bước của một bộ sinh đồng dư tuyến tính với $m = 2^{128}$. Đầu ra của nó không trả về trực tiếp trạng thái: nó trộn các bit cao vào các bit thấp bằng các phép dịch và phép nhân. Đây là họ PCG của Melissa O'Neill (2014) [@oneill2014]. Chu kỳ là $2^{128}$.
- `ChaCha8` được xây dựng từ mã dòng ChaCha với 8 vòng. Nó chậm hơn PCG, nhưng an toàn cho khóa và mật khẩu. Các hàm của gói không cần bộ sinh, như `rand.Float64()`, dùng một bộ sinh `ChaCha8` với hạt giống lấy từ hệ điều hành.

Một chương trình tạo một bộ sinh từ một hạt giống và yêu cầu nó cho các số. Trong các ví dụ của cuốn sách này, `rand.New(rand.NewPCG(1, 2026))` tạo một bộ sinh PCG với hai từ hạt giống 1 và 2026. Số `Float64` đầu tiên của nó là $0.864402$, và số này như nhau trên mọi máy tính và trong mọi lần chạy.

Phương thức `Float64` trả về mỗi số trong $2^{53}$ số $j / 2^{53}$, $0 \le j < 2^{53}$, với cùng một xác suất, nếu các bit là công bằng. Giá trị 0 có thể xuất hiện, còn giá trị 1 thì không. Giá trị 0 có ý nghĩa với các công thức như $-\ln U$, như @pit:cl-log-zero đã cảnh báo.

## Hạt giống và khả năng tái lập

Một mô phỏng với hạt giống cố định là một chương trình tất định. Chạy lại nó, và nó cho cùng các số, cùng các ước lượng và cùng các lỗi. Đây là một ưu điểm lớn. Một phép kiểm thử có thể cố định hạt giống và kiểm tra các số chính xác, và người đọc có thể lặp lại một phép tính của cuốn sách này và nhận được các số trong văn bản. Mọi phép kiểm thử của các ví dụ Go đều cố định hạt giống của chúng.

Một hạt giống cố định có một cái giá: một lần chạy là một mẫu. Để thấy sự biến thiên của một ước lượng, hãy chạy mô phỏng với nhiều hạt giống, hoặc dùng một lần chạy dài và các khoảng sai số của @sec:sim-monte-carlo. Đừng bao giờ chọn hạt giống sau khi đã xem kết quả. Một hạt giống cho câu trả lời đẹp là một mẫu cỡ một bị chệch.

## Một bộ sinh không phải là gì

Một dãy giả ngẫu nhiên không phải là ngẫu nhiên, và các định lý của xác suất không áp dụng trực tiếp cho nó. Chương này làm việc với một sự lý tưởng hóa.

::: remark rem:sim-ideal (Bộ sinh lý tưởng)
Từ đây trở đi ta giả sử rằng một chương trình có thể rút một dãy $U_1, U_2, \dots$ các biến ngẫu nhiên độc lập, mỗi biến có phân phối đều trên $(0, 1)$. Mỗi định lý của chương này là một định lý về dãy lý tưởng này. Nó đúng cho một chương trình trong chừng mực bộ sinh bắt chước được dãy lý tưởng, và @sec:sim-testing kiểm định điều đó.
:::

Vậy một mô phỏng có hai loại sai số. Loại thứ nhất là sai số ngẫu nhiên của một mẫu hữu hạn, mà @thm:monte-carlo-error đo. Loại thứ hai là sai số của mô hình: một bộ sinh tồi, hoặc một bộ lấy mẫu có lỗi. Loại thứ hai không nhỏ đi khi có thêm mẫu, và chỉ các phép kiểm định mới tìm ra nó.

::: check chk:sim-generators
1. Chạy bộ sinh $x_{k+1} = (5 x_k + 1) \bmod 8$ từ hạt giống 0. Chu kỳ của nó là bao nhiêu?
2. Một bộ sinh có trạng thái 32 bit. Một mô phỏng cần $10^{10}$ số. Điều gì sai?
3. Vì sao các phép thử của các ví dụ Go cố định hạt giống, và một hạt giống cố định không cho thấy điều gì?
:::
