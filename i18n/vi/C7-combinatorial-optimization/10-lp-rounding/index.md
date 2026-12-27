---
title: "Làm tròn nghiệm quy hoạch tuyến tính và phương pháp gốc-đối ngẫu"
source: content/C7-combinatorial-optimization/10-lp-rounding/index.md
source_hash: "fc161970"
translator: agent
reviewed_by: ""
---

Một thị trấn lập kế hoạch cho các trạm cứu hỏa. Thị trấn có bảy khu phố và bảy địa điểm có thể đặt trạm, và mỗi khu phố cần một trạm ở gần. Một bài toán quy hoạch tuyến tính tìm được ngay câu trả lời rẻ nhất: xây hai phần ba trạm ở chỗ này, một phần ba trạm ở chỗ kia, và nửa trạm ở mỗi nơi trong ba địa điểm khác. Không ai xây được như thế. @fig:lpro-opening cho thấy câu trả lời kỳ lạ này bên cạnh một phương án thật.

::: figure fig:lpro-opening {fig=c7-lpro-opening width=0.98}
Bảy khu phố từ a đến g và bảy địa điểm từ 1 đến 7 cho trạm cứu hỏa. Một đoạn thẳng có nghĩa là trạm ở địa điểm đó thì gần khu phố đó. (a) Nghiệm tốt nhất của bài toán quy hoạch tuyến tính. Phần tô màu của một hình tròn là phần của trạm được xây ở đó, và các phần có tổng $\frac{19}{6}$. (b) Một phương án tốt nhất trong các phương án thật, với bốn trạm ở các địa điểm 1, 2, 5 và 6.
:::

Câu trả lời kỳ lạ này có ích ở hai điểm. Giá trị $\frac{19}{6}$ của nó là một cận: phương án thật nào cũng cần ít nhất bốn trạm. Và các phần gợi ý nên xây ở đâu. Một địa điểm có phần lớn thì có lẽ là một địa điểm tốt. Vậy ta tính các phân số, rồi biến chúng thành các số nguyên. Câu hỏi của chương này là việc đó tốn bao nhiêu. Với các bài toán ở đây, ta chứng minh được một cái giá trước khi thấy thể hiện: nhiều nhất hai lần cận, nhiều nhất ba lần, hoặc nhiều nhất một lôgarit.

Có một cách thứ hai, và cách này không hề giải bài toán quy hoạch. Mỗi bài toán quy hoạch tuyến tính có một bài toán đối ngẫu, và mỗi nghiệm chấp nhận được của bài toán đối ngẫu cũng là một cận. Vậy ta để cho một nghiệm đối ngẫu tăng lên như nước dâng trong một dãy bể. Khi một bể đầy, ta mua thứ ứng với bể đó. Cuối cùng ta có một phương án thật và một cận. Đó là phương pháp gốc-đối ngẫu.

Mọi bài toán của chương này đều NP-khó, trừ bài toán đường đi ngắn nhất. Ta tìm một nghiệm tốt kèm theo một chứng minh rằng nó tốt.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một bài toán phủ thành một bài toán quy hoạch tuyến tính và dùng giá trị của nó làm cận;
- làm tròn một nghiệm phân số và chứng minh tỉ số, cả khi có trọng số;
- chứng minh rằng thuật toán tham lam cho bài toán phủ tập hợp tốn nhiều nhất một số điều hòa nhân với cận;
- dùng các phân số làm xác suất, rồi thay đồng xu bằng một phép tính;
- cho các biến đối ngẫu tăng lên, mua những gì đã được trả đủ, và bỏ những gì không cần;
- chạy bằng tay thuật toán cho rừng Steiner trên một đồ thị nhỏ;
- chọn địa điểm cho các kho hàng trong một không gian mêtric với tỉ số 3;
- dùng một góc có ít phân số của một bài toán quy hoạch để xếp việc cho các máy.

## Kiến thức cần có

Từ Chương 1, bạn cần tỉ số của một thuật toán xấp xỉ (@def:gopt-ratio) và các bài toán nới lỏng (@def:gopt-relaxation). Từ Chương 2, bạn cần tính đối ngẫu của các bài toán quy hoạch tuyến tính ở mọi dạng (@prop:pldy-duality) và điều kiện bù (@prop:pldy-slackness), và từ Chương 3 là ý tưởng về một lát cắt lớn dần theo đồng hồ (@prop:spst-cut-gap). Từ C4, bạn cần các [[extreme-point|điểm cực biên]] của tập đa diện (@def:cvxs-extreme-point), mà chúng ta gọi là các góc. Từ D12, bạn cần các bài toán [[np-hard|NP-khó]], thuật toán tham lam cho bài toán phủ tập hợp (@sec:grd-failures) và thuật toán Dijkstra (@alg:dijkstra). Từ D1, bạn cần số cạnh của các rừng (@prop:tree-forest-edges) và định lý Hall (@thm:hall). Mục 10.4 dùng [[expected-value|giá trị kỳ vọng]] và [[conditional-expectation|giá trị kỳ vọng có điều kiện]] trên các tập hữu hạn.
