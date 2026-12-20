---
title: "Tăng tốc Nesterov"
source: content/C4-optimization/07-acceleration/index.md
source_hash: "05f6b184"
translator: agent
reviewed_by: ""
---

Chương 6 kết thúc với một phương pháp chậm. Trên thung lũng @eq:gdes-valley với $\kappa = 100$, tức là $f(x, y) = \frac12 (x^2 + 100 y^2)$, phương pháp hạ gradient với bước $1/L$ cần $653$ bước từ $(1, 1)$ để đưa $f$ xuống dưới $10^{-6}$. Mỗi chữ số thập phân của độ chính xác tốn khoảng $\kappa$ bước (@cor:gdes-iteration-count).

Năm 1964 B. T. Polyak đề nghị cho các điểm lặp một bộ nhớ [@polyak1964]. Một quả cầu đang lăn giữ tốc độ của nó, và độ dốc chỉ làm thay đổi tốc độ đó. Cũng vậy, bước mới có thể lặp lại một phần của bước trước, $x_{k+1} - x_k \approx \beta (x_k - x_{k-1})$, và cộng thêm một bước gradient. Năm 1983 Yu. Nesterov tìm ra một biến thể của ý tưởng này dùng được cho mọi hàm lồi trơn [@nesterov1983]. Phương pháp của ông cần khoảng $\sqrt{\kappa}$ bước cho mỗi chữ số thay vì $\kappa$, như @fig:nest-opening cho thấy.

::: figure fig:nest-opening {fig=c4-nest-opening width=0.8}
Ba phương pháp trên thung lũng $\frac12 (x^2 + 100 y^2)$ từ $(1, 1)$, tất cả với các bước gradient có cỡ $1/L = 1/100$. Một bước cỡ này loại bỏ $y$ ngay lập tức, nên hình biểu diễn tọa độ thứ nhất $x_k$, tức là vị trí dọc theo đáy thung lũng, theo $k$. Phương pháp hạ gradient bò chậm: $x_{100} = 0.99^{100} = 0.366$. Phương pháp Nesterov với động lượng hằng $\frac{9}{11}$ của @sec:nest-strong giảm nhanh và đều. Phương pháp Nesterov với động lượng $(t_k - 1)/t_{k+1}$ của @sec:nest-method vượt quá điểm cực tiểu, xuống tới $-0.107$ tại $k = 49$, rồi ổn định. Ba phương pháp đưa $f$ xuống dưới $10^{-6}$ sau $653$, $84$ và $100$ bước (`TestCounts`).
:::

Có hai câu hỏi tiếp theo. Thứ nhất, một phương pháp chỉ thấy các gradient có thể nhanh tới mức nào? Ta chứng minh rằng không phương pháp nào như vậy vượt được bậc $1/k^2$ trên các hàm lồi $L$-trơn, và ta xây dựng hàm cho thấy điều đó. Thứ hai, phương pháp nào đạt bậc này? Phương pháp Nesterov đạt được, sai khác một hằng số nhân.

@sec:nest-heavy-ball nghiên cứu phương pháp quả cầu nặng của Polyak. Trên một hàm bậc hai tốc độ của nó là $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$, nhưng trên các hàm khác nó có thể không hội tụ. @sec:nest-lower-bounds định nghĩa các phương pháp chỉ thấy gradient và chứng minh các cận dưới bằng hàm xấu nhất của Nesterov. @sec:nest-method đưa ra phương pháp Nesterov và tốc độ của nó. @sec:nest-strong xét các hàm lồi mạnh với một động lượng hằng. @sec:nest-restart khởi động lại phương pháp khi $f$ tăng, bàn về ảnh hưởng của sai số trong gradient, và liên hệ phương pháp với một phương trình vi phân. @sec:nest-link-c1 giải thích tốc độ $\sqrt{\kappa}$ bằng các đa thức Chebyshev của C1, và so sánh các phương pháp với gradient liên hợp.

Các chương trình nằm trong `examples/C4/accel/` và dùng lại `examples/C4/gradient/` của Chương 6. Mỗi hình được vẽ bởi một chương trình trong `figs/C4/` có kiểm tra các con số của nó.

## Mục tiêu

Sau chương này bạn có thể:

- viết phương pháp quả cầu nặng và phương pháp Nesterov, và nói mỗi bước tốn bao nhiêu;
- tìm tốc độ của quả cầu nặng trên một hàm bậc hai từ các trị riêng của một ma trận $2 \times 2$, và chọn các tham số của nó;
- phát biểu mô hình của một phương pháp chỉ thấy gradient, và chứng minh cận dưới $3L \lVert x_0 - x^* \rVert^2 / (32 (k + 1)^2)$ bằng hàm xấu nhất của Nesterov;
- chứng minh tốc độ $2L \lVert x_0 - x^* \rVert^2 / (k + 1)^2$ của phương pháp Nesterov bằng một hàm giảm dọc theo các điểm lặp;
- chứng minh tốc độ $(1 - 1/\sqrt{\kappa})^k$ cho các hàm lồi mạnh, và đếm số bước cho một dung sai;
- khởi động lại phương pháp khi $f$ tăng, và giải thích vì sao tăng tốc nhạy với sai số trong gradient;
- liên hệ động lượng với các đa thức Chebyshev và với gradient liên hợp.

## Kiến thức cần có

Bạn cần Chương 2: các hàm $L$-trơn (@def:cvxf-l-smooth), các hàm lồi mạnh (@def:cvxf-strongly-convex), điều kiện bậc nhất (@thm:cvxf-first-order) và bổ đề giảm (@thm:cvxf-descent-lemma) cùng hệ quả @eq:cvxf-sufficient-decrease của nó. Bạn cần Chương 6: phương pháp hạ gradient với bước cố định, tốc độ $L \lVert x_0 - x^* \rVert^2 / (2k)$ của nó cho các hàm lồi (@thm:gdes-convex-rate) và tốc độ tuyến tính của nó khi hàm lồi mạnh (@thm:gdes-strong-rate). Từ A2 bạn cần [[spectral-radius|bán kính phổ]] và công thức Gelfand (@thm:man-gelfand), và các [[krylov-subspace|không gian con Krylov]] (@def:nla-krylov-subspace). Mục Liên hệ dùng các [[chebyshev-polynomial|đa thức Chebyshev]] của N3 và cận @thm:itm-cg-chebyshev của C1.
