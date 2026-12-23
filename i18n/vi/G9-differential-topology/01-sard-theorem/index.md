---
title: "Định lý Sard"
source: content/G9-differential-topology/01-sard-theorem/index.md
source_hash: "23d4048a"
translator: agent
reviewed_by: ""
---

Liệu một hàm có thể đi lên khi đạo hàm của nó bằng không? Trên một khoảng thì không. Nhưng giả sử đạo hàm chỉ bằng không tại các điểm của một tập $A$ đầy lỗ hổng. Hàm trong @fig:msrd-opening tăng từ $0$ đến $1$. Đạo hàm của nó liên tục, và bằng $0$ tại mỗi điểm của tập $C$ nằm dưới đồ thị. Tập các giá trị của hàm này trên $C$ không đếm được.

::: figure fig:msrd-opening {fig=g9-msrd-opening width=0.95}
Một hàm $g$ thuộc lớp $C^1$ và một tập $C$ có độ dài $0$. Đạo hàm $g'$ bằng $0$ tại mỗi điểm của $C$, và $g$ đi lên trong các khoảng hở của $C$. Các giá trị của $g$ trên $C$ tạo thành tập Cantor một phần ba giữa $K$ trên trục đứng.
:::

Tập các giá trị như vậy có thể lớn đến đâu? Trên đường thẳng, nó có độ dài $0$. Trên mặt phẳng, có một hàm thuộc lớp $C^1$ có đạo hàm bằng $0$ trên một tập mà các giá trị của hàm lấp đầy cả một khoảng. Một hàm thuộc lớp $C^2$ không thể làm được điều này.

G4 đã chứng minh định lý Sard cho các ánh xạ trơn. Chương này tìm chính xác số đạo hàm mà định lý cần. Sau đó chương dùng định lý cho ánh xạ trơn theo hai cách. Nghịch ảnh của một giá trị chính quy là một đa tạp có biên khi miền xác định có biên. Và mỗi đa tạp, compact hay không, là một tập con đóng của một không gian Euclid. Phần còn lại của cuốn sách dùng cả hai kết quả này.

## Mục tiêu

Sau chương này bạn có thể:

- tìm các điểm tới hạn và các giá trị tới hạn của một ánh xạ, bằng tay và bằng máy;
- nói định lý Sard cần bao nhiêu đạo hàm đối với một ánh xạ từ một đa tạp $m$ chiều vào một đa tạp $n$ chiều, và chứng minh điều đó;
- cắt một tập thành các mảnh sao cho dọc theo mỗi mảnh, mọi hàm triệt tiêu trên tập đó đều phẳng;
- dựng một hàm thuộc lớp $C^1$ có các giá trị tới hạn chứa một khoảng;
- xác định khi nào một tập mức hoặc một tập mức dưới là một đa tạp có biên;
- nhúng một đa tạp không compact vào $\mathbb{R}^{2n+1}$ thành một tập đóng.

## Kiến thức cần có

Từ G4 bạn cần giá trị chính quy và tập mức (@def:sie-regular-value, @thm:sie-regular-level-set), đa tạp có biên (@def:smf-manifold-with-boundary), và Chương 4: độ đo không, [[sard-theorem|định lý Sard]] cho các ánh xạ trơn, [[bump-function|hàm bướu]] và [[exhaustion-function|hàm vét cạn]]. Từ N2 bạn cần định lý hàm ngược và định lý hàm ẩn cho các ánh xạ thuộc lớp $C^k$ (@thm:inverse-function, @rem:inv-ck, @thm:implicit-function). [[cantor-set|Tập Cantor]] một phần ba giữa nằm ở N3, Mục 4.7. Bạn có thể đọc @sec:msrd-boundary và @sec:msrd-whitney mà không cần đọc từ @sec:msrd-small-sets đến @sec:msrd-sharp.
