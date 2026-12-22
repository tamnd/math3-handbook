---
title: Quá trình phân nhánh
source: content/P4-stochastic-processes/08-branching-processes/index.md
source_hash: "641df366"
translator: agent
reviewed_by: ""
---

Một người đàn ông có các con trai, các con trai lại có con trai, và đến một ngày không còn ai mang họ đó nữa. Một người bệnh lây cho những người khác, và đến một ngày không còn ai bị bệnh nữa. Trong cả hai trường hợp, mỗi cá thể để lại một số ngẫu nhiên cá thể mới, theo cùng một phân phối và độc lập với các cá thể khác. P1 định nghĩa quá trình này và tìm xác suất tuyệt chủng của nó. Chương này theo dõi quá trình theo thời gian. Một dòng tuyệt chủng nhanh đến mức nào, nó lớn đến đâu nếu nó sống sót, và tổng cộng nó có bao nhiêu thành viên?

Phần lớn các câu trả lời phụ thuộc vào một con số, số con trung bình $m$. Với $m < 1$ một dòng tuyệt chủng nhanh, với $m = 1$ nó tuyệt chủng chậm, và với $m > 1$ nó có thể sống mãi (@fig:brp-map). Các chứng minh dùng ba công cụ: các phép lặp của một hàm sinh, một martingale và một bước ngẫu nhiên. Trong phần cuối, các cá thể thuộc nhiều loại, hoặc chúng là những người bị nhiễm trong một dịch bệnh.

::: figure fig:brp-map {fig=p4-brp-map width=1.0}
Chương này trong một sơ đồ. Hàng trên có ba trường hợp của trung bình $m$, mỗi trường hợp với một công thức cho sự sống sót hoặc cho kích thước. Hàng dưới có ba phần của chương xét chung mọi trường hợp.
:::

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định từ phân phối số con xem một dòng có chắc chắn tuyệt chủng không, và tính xác suất tuyệt chủng với một cận sai số;
- nói một dòng tới hạn tuyệt chủng nhanh đến mức nào, và nó lớn đến đâu nếu nó vẫn còn sống;
- giải thích khi nào một dòng trên tới hạn tăng như $W m^n$ với một biến ngẫu nhiên dương $W$, và khi nào nó tăng chậm hơn;
- tìm phân phối của tổng số thành viên của một dòng;
- tìm ngưỡng của một quá trình nhiều loại từ ma trận trung bình của nó;
- ước lượng xác suất của một đợt bùng phát lớn của một dịch bệnh, và chặn sai số của ước lượng này.

## Kiến thức cần có

Từ P1 bạn cần [[probability-generating-function|hàm sinh xác suất]] và [[extinction-probability|xác suất tuyệt chủng]] (Chương 9), các phân phối Poisson (Chương 5), [[total-variation-distance|khoảng cách biến phân toàn phần]] và [[coupling|ghép cặp]] (Chương 12). Từ P3 bạn cần sự hội tụ của các [[supermartingale|martingale trên]] không âm (Chương 11) và các bổ đề của Borel và Cantelli. Từ Chương 2 của cuốn sách này bạn cần các trạng thái tạm thời và tính Markov.
