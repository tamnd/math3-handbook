---
title: "Các định lý hội tụ đơn điệu và hội tụ bị chặn"
source: content/N6-measure/06-convergence-theorems/index.md
source_hash: "9046ab56"
translator: agent
reviewed_by: ""
---

Chương 5 đã dựng tích phân. Chương này hỏi khi nào tích phân của một giới hạn bằng giới hạn của các tích phân. Hãy xem ba dãy hàm trên $[0, \infty)$, được vẽ trong @fig:mct-opening. Cái bướu $\mathbf{1}_{[n, n + 1]}$ trượt sang phải. Cái gai $n \mathbf{1}_{(0, 1/n)}$ ngày càng cao và hẹp. Cái bệ $\frac1n \mathbf{1}_{[0, n]}$ ngày càng rộng và thấp. Tại mỗi điểm mỗi dãy dần tới $0$, nhưng mỗi hàm có tích phân $1$. Vậy trong giới hạn toàn bộ khối lượng bị mất.

::: figure fig:mct-opening {fig=n6-mct-opening width=0.95}
Ba cách làm mất khối lượng, mỗi cách được vẽ với $n = 1, 2, 4$. Trái: các bướu trượt $\mathbf{1}_{[n, n + 1]}$. Giữa: các gai $n \mathbf{1}_{(0, 1/n)}$. Phải: các bệ trải rộng $\frac1n \mathbf{1}_{[0, n]}$. Mỗi hàm có diện tích $1$, và mỗi dãy dần tới $0$ tại mọi điểm.
:::

Các định lý của chương này nói khi nào điều đó không thể xảy ra. Nếu các hàm tăng, không có khối lượng nào bị mất (@sec:mct-monotone). Với các hàm $f_n \ge 0$, khối lượng chỉ có thể bị mất, không bao giờ được thêm (@sec:mct-fatou). Nếu mọi hàm nằm dưới một hàm khả tích, không có khối lượng nào bị mất (@sec:mct-dominated). Ba định lý này cho phép ta lấy đạo hàm dưới dấu tích phân (@sec:mct-parameter), thay điều kiện bị chặn bằng một điều kiện yếu hơn trên một không gian độ đo hữu hạn (@sec:mct-uniform-integrability), và tích phân một chuỗi từng số hạng (@sec:mct-series). Mục cuối dùng chúng cho các kỳ vọng của P1 (@sec:mct-link-p1).

## Mục tiêu

Sau chương này bạn có thể:

- nói mỗi định lý loại trừ cách nào trong ba cách làm mất khối lượng, và tìm hàm bao nhỏ nhất của một dãy;
- chứng minh định lý hội tụ đơn điệu, bổ đề Fatou và định lý hội tụ bị chặn, và dùng chúng với các điều kiện đúng hầu khắp nơi;
- tích phân một chuỗi hàm từng số hạng, và dựng một độ đo từ một mật độ;
- lấy đạo hàm một tích phân theo một tham số, với một hàm trội cho đạo hàm;
- kiểm tra tính khả tích đều của một họ hàm, và dùng định lý hội tụ Vitali;
- chứng minh bổ đề thứ nhất của Borel và Cantelli bằng cách tích phân một tổng các hàm chỉ thị.

## Kiến thức cần có

Từ Chương 2 bạn cần độ đo (@def:salg-measure). Từ Chương 4 bạn cần các hàm đo được, giới hạn của chúng và các hàm bậc thang của chúng (@def:mfn-measurable, @thm:mfn-limits, @thm:mfn-simple-approx). Từ Chương 5 bạn cần tích phân của một hàm $f \ge 0$, bổ đề chính của nó và tính cộng tính của nó (@def:lint-nonnegative, @thm:lint-simple-increasing, @thm:lint-additive). Bạn cần các hàm khả tích (@def:lint-integrable, @def:lint-integral) và các sự kiện rằng một tập không không làm đổi một tích phân và một hàm khả tích hữu hạn hầu khắp nơi (@prop:lint-zero-ae, @prop:lint-finite-ae). Chương này cũng dùng @prop:lint-markov, @thm:lint-absolute-continuity, @prop:lint-counting, @thm:lint-improper và @prop:lint-sinc. Từ N1 bạn cần hàm gamma (@def:gamma-function) và định lý giá trị trung bình (@thm:mean-value).
