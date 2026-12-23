---
title: "Khử ngẫu nhiên bằng kỳ vọng có điều kiện"
source: content/D4-probabilistic-method/11-derandomization/index.md
source_hash: "dd3e6d8b"
translator: agent
reviewed_by: ""
---

Đồ thị Petersen có 15 cạnh. Một tập đỉnh ngẫu nhiên cắt mỗi cạnh với xác suất $1/2$, nên D1 kết luận rằng có một lát cắt với ít nhất 8 cạnh (@prop:large-cut). Chứng minh đó không chỉ ra lát cắt nào như vậy. Liệu ta có thể tìm một lát cắt như thế mà không dùng bit ngẫu nhiên, và không phải xét hết $2^{10}$ tập hay không?

::: figure fig:drnd-opening {fig=d4-drnd-opening width=1}
Phương pháp kỳ vọng có điều kiện trên đồ thị Petersen. (a) Các đỉnh được đặt theo thứ tự $0, 1, \dots, 9$; mỗi đỉnh đi sang phía đối diện với phần lớn các láng giềng đã được đặt của nó, và khi hòa thì đi sang phía sáng. 12 cạnh đậm là các cạnh bị cắt. (b) Trung bình có điều kiện của kích thước lát cắt sau mỗi bước: nó bắt đầu ở $7.5$, không bao giờ giảm, và kết thúc ở kích thước 12 của lát cắt tìm được. Không lát cắt nào của đồ thị Petersen có nhiều hơn 12 cạnh.
:::

Câu trả lời là có, và công cụ chính là giá trị trung bình. Đặt các đỉnh lần lượt từng đỉnh một. Trung bình của kích thước lát cắt, khi biết các phía đã chọn, là trung bình cộng của hai giá trị trung bình sau bước tiếp theo, nên một trong hai lựa chọn không làm nó giảm. Ở cuối, trung bình chính là kích thước của lát cắt.

Chương này biến các chứng minh bằng phương pháp mômen bậc nhất thành thuật toán. Phương pháp kỳ vọng có điều kiện tìm được các lát cắt lớn, các phép gán thỏa phần lớn các mệnh đề tuyển, và các phép tô màu $K_n$ có ít clique đơn sắc. Trong một trò chơi, nó cho Breaker một chiến lược. Khi trung bình có điều kiện khó tính, một cận trên có cùng tính chất lấy trung bình sẽ làm thay việc đó. Nếu một chứng minh chỉ dùng tính độc lập $k$-bộ, việc tìm kiếm trên một không gian mẫu nhỏ sẽ thay cho lựa chọn ngẫu nhiên. Chương kết thúc với một cận dưới cho kích thước của các không gian như vậy.

## Mục tiêu

Sau chương này, bạn có thể:

- chạy phương pháp kỳ vọng có điều kiện trên các lát cắt, các công thức $k$-SAT và các phép tô màu $K_n$;
- chứng minh định lý của Erdős và Selfridge và áp dụng nó cho trò chơi Ramsey;
- dựng một hàm ước lượng bi quan, và cân bằng một hệ tập với độ lệch nhỏ hơn $\sqrt{2n \ln(2m)}$ bằng một thuật toán tất định;
- dựng các biến độc lập $k$-bộ từ các đa thức trên một trường nguyên tố, và tìm kiếm trên một không gian như vậy;
- chứng minh rằng một không gian độc lập $k$-bộ gồm $n$ biến không hằng có ít nhất $\sum_{i \le k/2} \binom{n}{i}$ điểm;
- chạy các thuật toán của chương dưới dạng chương trình.

## Kiến thức cần có

Từ D1, bạn cần [[graph-cut|lát cắt]] (@def:dp-cut, @prop:large-cut), [[expectation-finite|kỳ vọng]] trên một không gian hữu hạn (@def:expectation-finite, @thm:linearity-expectation-finite), [[indicator-variable|biến chỉ thị]] (@def:indicator-variable), [[ramsey-number|số Ramsey]] (@def:ramsey-number) và các clique [[monochromatic|đơn sắc]] (@def:monochromatic). Từ P1, bạn cần [[conditional-probability|xác suất có điều kiện]] (@def:conditional-probability), [[conditional-expectation|kỳ vọng có điều kiện]] khi biết một giá trị (@def:conditional-expectation-value), [[independent-random-variables|các biến ngẫu nhiên độc lập]] (@def:independent-random-variables, @thm:expectation-product-independent), [[pairwise-independent|tính độc lập từng đôi]] (@prop:pairwise-not-mutual), cận hợp (@thm:union-bound) và bất đẳng thức Markov (@thm:markov-inequality). Từ A1, bạn cần trường (@def:field), sự độc lập tuyến tính (@thm:exchange) và các danh sách trực chuẩn (@def:inner-product, @thm:orthogonal-independent). Từ Chương 1, bạn cần [[first-moment-method|phương pháp mômen bậc nhất]] (@rem:fmm-method) và số trung bình các clique đơn sắc (@eq:fmm-ramsey-mean). Từ Chương 2, bạn cần các tập độc lập thu được bằng phép xóa (@thm:altr-independent). Từ Chương 10, bạn cần [[discrepancy|độ lệch]] (@def:dsc-discrepancy) và phép tô màu ngẫu nhiên (@thm:dsc-random).
