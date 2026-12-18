---
title: Họ logistic và hiện tượng nhân đôi chu kỳ
source: content/N10-dynamical-systems/07-logistic-family/index.md
source_hash: "5df3ffb0"
translator: agent
reviewed_by: ""
---

Một quần thể có các thế hệ tách biệt, chẳng hạn các loài côn trùng sinh sản mỗi năm một lần, có thể được mô hình hóa bằng một quy tắc $x_{n+1} = \mu x_n (1 - x_n)$. Ở đây $x_n$ là kích thước của thế hệ $n$, tính theo tỉ lệ với kích thước lớn nhất có thể, và $\mu$ là tốc độ tăng trưởng. Về lâu dài $x_n$ sẽ ra sao? Với $\mu < 3$ nó ổn định tại một kích thước cố định. Tăng $\mu$ lên, và @fig:logi-opening cho thấy câu trả lời thay đổi. Kích thước cố định tách thành hai kích thước luân phiên nhau, rồi thành bốn, tám và mười sáu, tại các giá trị của $\mu$ dồn sát vào nhau. Vượt qua chúng, các kích thước lấp đầy cả những dải, bị ngắt quãng bởi các cửa sổ trong đó quần thể trở lại một chu trình.

::: figure fig:logi-opening {fig=n10-logi-opening panels=1 width=1.0}
Biểu đồ rẽ nhánh của họ logistic $f_\mu(x) = \mu x (1 - x)$ với $2.8 \le \mu \le 4$. Phía trên mỗi giá trị của $\mu$, biểu đồ đánh dấu các điểm mà quỹ đạo của $\frac12$ đi qua sau $1000$ bước, đậm hơn ở nơi có nhiều điểm hơn trong số $5000$ điểm rơi vào. Các vạch đánh dấu các lần lật tại $\mu_1 = 3$ và $\mu_2 = 1 + \sqrt6 = 3.4495$, giới hạn $\mu_\infty = 3.5699$ của thác, và $1 + \sqrt8 = 3.8284$, nơi cửa sổ chu kỳ ba mở ra.
:::

Chương này giải thích bức tranh đó, trong chừng mực nó có thể được giải thích bằng các công cụ của một khóa học đầu tiên. Hầu hết các quỹ đạo của ánh xạ logistic dần tới một điểm bất động khi $\mu \le 3$, và ta chứng minh điều đó. Sau đó điểm bất động nhường chỗ cho một chu trình chu kỳ $2$, và các chu trình chu kỳ $2^n$ nối tiếp nhau thành một thác. Một ánh xạ liên tục của một khoảng không thể có các chu kỳ một cách tùy ý. Định lý Sharkovskii sắp thứ tự các số nguyên dương sao cho mỗi chu kỳ kéo theo mọi chu kỳ đứng sau nó trong thứ tự, và chu kỳ ba, số đầu tiên trong thứ tự, kéo theo tất cả. Đạo hàm Schwarz giải thích vì sao biểu đồ chỉ cho thấy một chu trình tại mỗi lúc: ánh xạ logistic có nhiều nhất một chu trình hút, và quỹ đạo của $\frac12$ tìm ra nó. Feigenbaum phát hiện rằng thác có cùng các tỉ lệ trong mọi họ trơn có hình dạng này, đo bằng hai hằng số phổ quát. Mục cuối mã hóa quỹ đạo của $\frac12$ bằng các chữ cái, một bước đầu tiên hướng tới động lực ký hiệu của Chương 8.

## Mục tiêu

Sau chương này bạn có thể:

- suy ra ánh xạ logistic từ phương trình logistic, và chứng minh rằng với $0 < \mu \le 3$ mọi quỹ đạo dần tới một điểm bất động;
- theo dõi sự ra đời của chu trình $2$ điểm tại $\mu = 3$ và thác các lần nhân đôi chu kỳ, và tính một biểu đồ rẽ nhánh;
- phát biểu thứ tự Sharkovskii, tìm một quỹ đạo tuần hoàn từ một vòng các khoảng phủ nhau, và chứng minh rằng chu kỳ ba kéo theo mọi chu kỳ;
- mô tả cửa sổ chu kỳ ba và các tập xáo trộn của Li và Yorke;
- tính đạo hàm Schwarz, và dùng định lý Singer để chứng tỏ rằng ánh xạ logistic có nhiều nhất một chu trình hút;
- tính các tham số siêu ổn định của thác bằng phương pháp Newton, và ước lượng các hằng số Feigenbaum $\delta$ và $\alpha$ từ chúng;
- tính dãy nhào trộn của một ánh xạ đơn đỉnh và so sánh các hành trình theo thứ tự của nó.

## Kiến thức cần có

Từ Chương 1 bạn cần các điểm tuần hoàn và chu kỳ nguyên tố của chúng (@def:orb-periodic-point, @lem:orb-prime-period), và các điểm bất động hút và đẩy (@def:orb-attracting-point, @thm:orb-attracting, @prop:orb-repelling). Bạn cũng cần đạo hàm dọc một chu trình (@prop:orb-cycle-derivative), biểu đồ mạng nhện (@alg:orb-cobweb), và chính ánh xạ logistic (@ex:orb-logistic-fixed, @ex:orb-logistic-two-cycle, @prop:orb-tent-logistic). Từ N1 bạn cần định lý giá trị trung gian (@thm:intermediate-value), định lý giá trị trung bình (@thm:mean-value) và phương trình logistic (@eq:ode-logistic). Chương 5 xử lý phép lật, rẽ nhánh làm nhân đôi một chu kỳ, cho các họ tổng quát; chương này chỉ dùng trường hợp của ánh xạ logistic, và tính trực tiếp trường hợp đó.
