---
title: Hội tụ yếu, tính chặt và định lý Prokhorov
source: content/P3-probability-theory/05-weak-convergence/index.md
source_hash: "23df0b2f"
translator: agent
reviewed_by: ""
---

Tung một đồng xu cho mặt ngửa với xác suất $0.3$, đếm số mặt ngửa trong $n$ lần tung, và chuẩn hóa số đếm đó. @fig:wconv-opening vẽ phân phối của kết quả với $n = 5$, $20$ và $100$ dưới dạng một biểu đồ tần suất, cùng với mật độ chuẩn. Các cột tiến gần đến đường cong, nhưng mỗi phân phối vẫn tập trung trên một lưới điểm, và phân phối chuẩn gán cho mỗi lưới như vậy xác suất $0$. Vậy các phân phối không hội tụ theo từng tập. Chúng hội tụ theo một nghĩa yếu hơn: kỳ vọng của mỗi hàm liên tục bị chặn hội tụ. Với $\cos x$, chương trình Go của chương này cho các kỳ vọng $0.5989$, $0.6046$ và $0.6062$, và giới hạn chuẩn là $e^{-1/2} = 0.6065$.

::: figure fig:wconv-opening {fig=p3-wconv-opening width=1.0 panels=3}
Phân phối của một số đếm nhị thức đã chuẩn hóa với $p = 0.3$, vẽ thành các cột có tổng diện tích $1$, so với mật độ chuẩn tắc (nét đứt). (a) $n = 5$. (b) $n = 20$. (c) $n = 100$. Các cột tiến gần đến đường cong, nhưng mỗi phân phối gán cho lưới các nguyên tử của nó xác suất $1$.
:::

Kiểu hội tụ này là chủ đề của chương. P1 đã định nghĩa hội tụ theo phân phối trên đường thẳng thông qua các hàm phân phối. Ở đây nó trở thành sự hội tụ yếu của các phân phối trên một không gian mêtric, và hai khái niệm trùng nhau trên đường thẳng. Định lý portmanteau cho năm dạng tương đương của nó, và định lý ánh xạ liên tục chuyển nó qua các hàm. Định lý chọn Helly và định lý Prokhorov xác định khi nào một dãy phân phối có một dãy con hội tụ. Câu trả lời là tính chặt: không có khối lượng nào được phép thoát ra vô cùng. Phép biểu diễn Skorokhod biến hội tụ yếu thành hội tụ hầu chắc chắn trên một không gian, và bổ đề Slutsky kết hợp nó với hội tụ theo xác suất. Hai khoảng cách giữa các phân phối, khoảng cách Lévy và khoảng cách Kolmogorov, đo xem một phân phối cách giới hạn của nó bao xa.

Các ví dụ Go tính các kỳ vọng chính xác dưới các phân phối nhị thức, hai khoảng cách nói trên, và thống kê t của các mẫu chuẩn với một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy, nên các mẫu của chúng khác với các mẫu của các ví dụ Go.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa sự hội tụ yếu của các phân phối trên một không gian mêtric, và chỉ ra rằng trên đường thẳng nó là hội tụ theo phân phối;
- chứng minh định lý portmanteau, và tìm các tập liên tục của một phân phối;
- áp dụng định lý ánh xạ liên tục cho bình phương, giá trị lớn nhất và các hàm khác của một dãy hội tụ;
- chứng minh định lý chọn Helly, và giải thích khối lượng thoát ra vô cùng như thế nào;
- xác định một họ phân phối có chặt hay không, và dùng định lý Prokhorov để có các dãy con hội tụ;
- dựng phép biểu diễn Skorokhod trên đường thẳng bằng phép biến đổi phân vị, và dùng nó để chứng minh các định lý giới hạn;
- áp dụng bổ đề Slutsky cho thống kê t, và tính khoảng cách Lévy và khoảng cách Kolmogorov giữa hai phân phối.

## Kiến thức cần có

Từ P1, bạn cần hội tụ theo phân phối (Chương 10), định lý giới hạn trung tâm cùng định lý de Moivre và Laplace (Chương 11) và phép biến đổi phân vị (Chương 3). Từ N6, bạn cần các định lý hội tụ (Chương 6), và định lý biểu diễn Riesz cùng sự hội tụ yếu của các độ đo (Chương 12). Từ Chương 1 và 2, bạn cần các phân phối, phép dựng bằng phân vị, và các kiểu hội tụ cùng tính khả tích đều.
