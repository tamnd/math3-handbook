---
title: Không gian xác suất, biến ngẫu nhiên và phân phối trên nền lý thuyết độ đo
source: content/P3-probability-theory/01-measure-foundations/index.md
source_hash: "9ec33967"
translator: agent
reviewed_by: ""
---

Tung một đồng xu cân đối hết lần này đến lần khác, và hỏi: xác suất để mặt ngửa đầu tiên xuất hiện ở một vị trí chẵn là bao nhiêu? Mặt ngửa đầu tiên xuất hiện ở vị trí $k$ với xác suất $2^{-k}$, nên câu trả lời là $\frac14 + \frac1{16} + \frac1{64} + \cdots = \frac13$. Câu trả lời thì dễ. Câu hỏi đằng sau nó khó hơn: dãy các lần tung này sống trên không gian xác suất nào? @fig:pspace-opening đưa ra ba câu trả lời. Các lần tung có thể là các nhánh của một cây nhị phân vô hạn, là các chữ số nhị phân của một điểm được chọn đều trong $[0, 1)$, hoặc là đầu ra của một chương trình với một hạt giống cố định. Mỗi mô hình cho biến cố một hình dạng riêng, và mô hình nào cũng cho nó xác suất $\frac13$.

::: figure fig:pspace-opening {fig=p3-pspace-opening width=1.0 panels=3}
Biến cố “mặt ngửa đầu tiên xuất hiện ở một vị trí chẵn” trong ba mô hình của một đồng xu cân đối, với 1 là mặt ngửa. (a) Trong cây của $\{0, 1\}^{\mathbb{N}}$, nó là tập các nhánh bắt đầu bằng $01$, $0001$, $000001$, và cứ thế tiếp tục. (b) Trong mô hình chữ số nhị phân, nó là hợp của các khoảng $[\frac14, \frac12)$, $[\frac1{16}, \frac18)$, và cứ thế tiếp tục, có tổng độ dài $\frac13$. (c) Trong một mô phỏng, nó là một tần suất, ổn định dần quanh $\frac13$.
:::

P1 đã xây dựng xác suất trên một σ-đại số, và N6 đã xây dựng độ đo và tích phân. Chương này ghép hai thứ đó lại và cố định ngôn ngữ của cuốn sách. Một không gian xác suất là một không gian độ đo có khối lượng $1$. Một biến ngẫu nhiên là một ánh xạ đo được, và phân phối của nó là ảnh của xác suất qua ánh xạ đó. Hai mô hình có cùng phân phối thì cho cùng một câu trả lời với mỗi câu hỏi về biến đó. Vì vậy trong phần lớn cuốn sách, không gian xác suất lùi về phía sau, và các phân phối bước lên phía trước.

Chương này thêm bốn công cụ mà P1 chưa cần. Một phần tử ngẫu nhiên có thể nhận giá trị trong một không gian đo được bất kỳ: một dãy, một vectơ hay một hàm liên tục. σ-đại số của một biến ngẫu nhiên chứa các biến cố mà biến đó quyết định, và bổ đề Doob-Dynkin nói rằng một biến được quyết định bởi các biến cố này là một hàm của biến thứ nhất. Mỗi phân phối trên đường thẳng là một hỗn hợp của một phân phối rời rạc, một phân phối có hàm mật độ và một phân phối kỳ dị như phân phối Cantor. Cuối cùng, chỉ một số có phân phối đều cũng cho ra cả một dãy các biến độc lập với những phân phối tùy ý ta muốn. Một chương trình Go thực hiện từng bước này, với các hạt giống cố định và những con số mà các bài kiểm thử kiểm tra.

## Mục tiêu

Sau chương này, bạn có thể:

- đưa ra ba mô hình của một dãy vô hạn các lần tung, và chứng tỏ rằng chúng cho dãy đó cùng một phân phối;
- kiểm tra một ánh xạ là một phần tử ngẫu nhiên bằng cách thử trên một họ sinh của σ-đại số, và chứng minh hai phân phối bằng nhau nhờ định lý π-λ;
- mô tả σ-đại số sinh bởi một biến ngẫu nhiên, và viết một biến mà nó quyết định thành một hàm của biến ngẫu nhiên đó;
- tách một phân phối trên đường thẳng thành phần rời rạc, phần liên tục tuyệt đối và phần kỳ dị, và làm việc với phân phối Cantor;
- lấy mẫu một phân phối bất kỳ trên đường thẳng từ một số có phân phối đều, và dựng một dãy các biến độc lập từ một số có phân phối đều;
- nói được những kết quả nào của P1 được cuốn sách chứng minh trong trường hợp tổng quát, và ở đâu.

## Kiến thức cần có

Từ P1, bạn cần Chương 1 và Chương 3: không gian xác suất, biến ngẫu nhiên, hàm phân phối và phép biến đổi phân vị. Tập Vitali của P1, Mục 1.8, và các biến cố độc lập của P1, Chương 2, sẽ xuất hiện lại trong phần bài tập. Từ N6, bạn cần Chương 2 (σ-đại số, định lý π-λ và tính duy nhất của độ đo) và Chương 3 (độ đo Lebesgue và các độ đo của hàm phân phối). Bạn cũng cần Chương 4 (ánh xạ đo được và độ đo ảnh) và các chữ số nhị phân của N6, Chương 7. @sec:pspace-line dùng định lý Radon-Nikodym của N6, Chương 9, trong một chứng minh.
