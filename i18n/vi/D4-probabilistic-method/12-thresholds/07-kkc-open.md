---
title: "Những gì còn lại"
source: content/D4-probabilistic-method/12-thresholds/07-kkc-open.md
source_hash: "1588f415"
translator: agent
reviewed_by: ""
---

Định lý Park-Pham giải quyết giả thuyết Kahn và Kalai, nhưng nó còn để ngỏ nhiều câu hỏi. Mục này nêu tên một vài câu hỏi trong số đó và các kết quả mà chương không chứng minh.

## Giá trị của hằng số

@thm:kkc-park-pham cho giả thuyết với $K = 46.2$, và chứng minh không hề cố làm cho hằng số này nhỏ. Lưới $2 \times 2$ cho một cận dưới. Ở đó $\ell = 2$ và $p_c/q > 1.297$, theo bảng của @sec:kkc-expectation, và giả thuyết cần $p_c/q \le K \ln 2$. Vậy $K > 1.87$.

Với $\ell$ lớn, @prop:kkc-log-gap cho thấy không thể bỏ lôgarit. Với các hàng của lưới $n \times n$, nó cho
$$ \frac{p_c(\mathcal{F}_n)}{q(\mathcal{F}_n) \ln \ell(\mathcal{F}_n)} > \frac{n L}{(n + L) \ln n} , \qquad L = \ln \frac{n}{\ln 2} , $$
và vế phải dần tới $1$ khi $n \to \infty$. Vậy không có cận nào dạng $p_c \le K q \, g(\ell)$ đúng với một hàm $g$ thỏa mãn $g(\ell)/\ln \ell \to 0$. Giá trị tốt nhất của $K$, cho mọi $\ell$ hay cho $\ell$ lớn, chưa được giải quyết trong các nguồn của chương này.

## Các câu hỏi của Talagrand

Talagrand nghiên cứu các tập con ngẫu nhiên $X_p$ thông qua các *quá trình chọn* [@talagrand2006]. Một quá trình chọn lấy tổng trọng số của các điểm của $X_p$, với mỗi hàm trọng số trong một lớp, và hỏi giá trị lớn nhất của các tổng này. Ông phát biểu một số giả thuyết về chúng bằng ngôn ngữ của các phủ [@talagrand2010]. Mỗi giả thuyết nói rằng nếu một họ là nhỏ theo một nghĩa yếu thì có một phủ cho thấy điều đó theo một cách tường minh. Ngưỡng kỳ vọng phân số của @sec:kkc-conjecture ra đời từ công trình này.

Park và Pham đã chứng minh một trong các giả thuyết này về quá trình chọn, bằng một phương pháp gần với các mảnh của @sec:kkc-park-pham [@parkpham2024b]. Một giả thuyết khác của Talagrand nói rằng có một hằng số $K'$ với $q_f(\mathcal{F}) \le K' q(\mathcal{F})$ cho mỗi họ tăng không tầm thường $\mathcal{F}$. Một bản tiền ấn phẩm của OpenAI, đề ngày 23 tháng 9 năm 2026, công bố một chứng minh, kèm theo một chứng minh hình thức bằng Lean [@openai2026]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó. Nếu giả thuyết đúng, hai dạng của định lý là như nhau, sai khác các hằng số.

## Ngưỡng sắc

Các ngưỡng của chương này định vị $p_c$ sai khác một thừa số hằng hoặc một thừa số $\ln \ell$. Chúng không nói gì về độ rộng của cửa sổ mà trong đó $\mu_p(\mathcal{F})$ tăng từ $\varepsilon$ lên $1 - \varepsilon$. Ngưỡng là *sắc* khi cửa sổ này nhỏ so với $p_c$. Chu trình Hamilton trong $G(n, p)$ có ngưỡng sắc. Tính chất chứa một tam giác thì không.

Friedgut đưa ra một tiêu chuẩn cho điều này [@friedgut1999]. Nói đại khái, một tính chất đồ thị đơn điệu có ngưỡng sắc trừ khi nó gần với một tính chất địa phương. Một ví dụ của tính chất địa phương là tính chất chứa một trong vài đồ thị con nhỏ cố định. Định lý của ông dùng các độ ảnh hưởng và giải tích Fourier trên khối lập phương $\{0, 1\}^X$. Nó không suy ra được từ các phương pháp của chương này.

## Những gì chương này chưa bàn đến

Chương này đã phát biểu @prop:kkc-jkv, @prop:kkc-montgomery và @thm:kkc-alwz mà không chứng minh, và chỉ nêu tên các cận hoa hướng dương về sau cùng định lý về quá trình chọn.

Cuốn D7 Tổ hợp cực trị tiếp tục nghiên cứu hoa hướng dương và các hệ tập có mẫu bị cấm. Cuốn D18 Đồ thị ngẫu nhiên trình bày chi tiết các ngưỡng của $G(n, p)$, với ngưỡng sắc của chu trình Hamilton và sự chuyển pha.
