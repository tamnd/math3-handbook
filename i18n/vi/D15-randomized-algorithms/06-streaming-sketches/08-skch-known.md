---
title: "Những gì đã biết"
source: content/D15-randomized-algorithms/06-streaming-sketches/08-skch-known.md
source_hash: "609c6a38"
translator: agent
reviewed_by: ""
---

Mục này phát biểu các kết quả mà chương không chứng minh. Mỗi kết quả đi kèm nguồn mà chúng tôi đã đọc.

## Các cận dưới

Cả tính ngẫu nhiên và sự gần đúng đều cần thiết. Theo @prop:skch-deterministic-lower, một thuật toán tất định ước lượng $F_0$ trong phạm vi thừa số $1.1$ cần bộ nhớ tuyến tính theo $n$. Alon, Matias và Szegedy chứng minh điều tương tự cho các mômen khác: với mọi số nguyên $k \ne 1$, một thuật toán tất định ước lượng $F_k$ với sai số tương đối không quá $0.1$ cần $\Omega(n)$ bit [@alonmatiasszegedy1999, Proposition 3.7]. Một câu trả lời chính xác cần $\Omega(n)$ bit ngay cả khi có tính ngẫu nhiên, nếu nó phải đúng với xác suất ít nhất là $1 - \gamma$ với một $\gamma < 1/2$ cố định [@alonmatiasszegedy1999, Proposition 3.8].

Với các mômen bậc cao, tính ngẫu nhiên và sự gần đúng cùng nhau vẫn không đủ. Với mỗi $k > 5$ cố định, một thuật toán ngẫu nhiên hóa ước lượng $F_k$ với sai số tương đối không quá $0.1$, với xác suất thất bại nhỏ hơn một $\gamma < 1/2$ cố định, cần $\Omega(n^{1-5/k})$ bit [@alonmatiasszegedy1999, Theorem 3.2]. Cùng bài báo đó chỉ ra rằng $F_\infty$ cần $\Omega(n)$ bit, ngay cả với sai số tới $F_\infty/3$ [@alonmatiasszegedy1999, Proposition 3.1]. Các chứng minh quy dẫn từ các bài toán truyền thông giữa hai người chơi, như trong @exr:skch-equality-reduction. Vậy $F_0$, $F_1$ và $F_2$ khác với $F_k$ có $k > 5$: chúng có các bản phác thảo có kích thước là đa thức theo $\log n$ và $1/\varepsilon$.

## Đếm số phần tử phân biệt trong bộ nhớ tối ưu

Các bản phác thảo của @sec:skch-distinct lưu $O(\varepsilon^{-2})$ giá trị băm, mỗi giá trị $O(\log n)$ bit. Kane, Nelson và Woodruff đưa ra một thuật toán ước lượng $F_0$ trong phạm vi thừa số $1 \pm \varepsilon$, với xác suất ít nhất là $2/3$, trong $O(\varepsilon^{-2} + \log n)$ bit, và với thời gian $O(1)$ cho một lần cập nhật và một lần báo [@kanenelsonwoodruff2010]. Tính đến ngày 2026-12-29, bộ nhớ của nó là tối ưu với một xác suất thất bại hằng số: nó khớp với các cận dưới mà bài báo trích dẫn, sai khác một thừa số hằng. Thuật toán này phức tạp hơn nhiều so với các bản phác thảo của chương này.

## Lấy mẫu thay cho phép băm

Chakraborty, Vinodchandran và Meel tìm ra một bộ ước lượng của $F_0$ không cần hàm băm [@chakrabortyvinodchandranmeel2022]. Nó giữ một tập $X$ có số phần tử nhiều nhất là một số cố định và một tỷ lệ lấy mẫu $p$, bắt đầu ở $1$. Mỗi phần tử vừa đến trước hết bị xóa khỏi $X$ rồi được đặt lại với xác suất $p$. Khi $X$ đầy, mỗi phần tử của nó ở lại với xác suất $1/2$, và $p$ giảm một nửa. Nếu $X$ vẫn đầy sau lần giảm một nửa này, thuật toán dừng với đầu ra “thất bại”. Giá trị báo là $|X|/p$. Chứng minh chỉ cần các công cụ của D15, Chương 2. @exr:skch-cvm trình bày nó theo từng bước.

Phép phân tích đã đòi hỏi sự cẩn thận. Các tác giả ghi chú rằng một phiên bản trước khẳng định sai rằng mỗi phần tử đã thấy nằm trong $X$ một cách độc lập với cùng một xác suất $p$. Khẳng định này không được dùng trong chứng minh. Họ cũng ghi chú rằng $|X|/p$ không phải là một ước lượng không chệch của $F_0$.

## Chương này dẫn tới đâu

Bản phác thảo AMS là một ánh xạ tuyến tính ngẫu nhiên từ $\mathbb{R}^n$ tới $\mathbb{R}^{g\ell}$ mà đầu ra của nó giữ $\|f\|_2$ sai khác một thừa số $1 \pm \varepsilon$. Chương về giảm số chiều và láng giềng gần nhất của tập này nghiên cứu các ánh xạ tuyến tính ngẫu nhiên giữ độ dài của nhiều vectơ cùng một lúc. Phương pháp là như nhau: một mômen bậc hai cho một vectơ, rồi sự tập trung và một cận hợp. C5 Phân tích dữ liệu, trong chương về các phép chiếu ngẫu nhiên, giải các bài toán bình phương tối thiểu trên một bản phác thảo ngẫu nhiên. C26 Đại số tuyến tính số ngẫu nhiên nén cả các ma trận bằng các bản phác thảo ngẫu nhiên, cho xấp xỉ hạng thấp, bình phương tối thiểu và ước lượng vết.

::: check chk:skch-known

1. Vì sao $F_0$ dễ hơn $F_6$ với các thuật toán luồng dữ liệu?
2. Kết quả nào của mục này nói rằng @thm:skch-ams cần tính ngẫu nhiên?
3. Vì sao bộ ước lượng của Chakraborty, Vinodchandran và Meel không cần hàm băm?
:::
