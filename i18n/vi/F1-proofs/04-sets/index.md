---
title: Tập hợp
source: content/F1-proofs/04-sets/index.md
source_hash: "582994a1"
translator: agent
reviewed_by: ""
---

Hãy viết ra các ước của 12: đó là 1, 2, 3, 4, 6 và 12. Bây giờ hãy viết ra các ước của 18: đó là 1, 2, 3, 6, 9 và 18. Mỗi danh sách là một đối tượng có sáu thành viên, và ta có thể so sánh hai đối tượng này. Bốn số 1, 2, 3 và 6 có mặt trong cả hai danh sách. Chúng là các ước chung của 12 và 18, và số lớn nhất trong chúng, 6, là ước chung lớn nhất. @fig:sets-opening đặt hai danh sách vào hai hình tròn chồng lên nhau, với các số chung nằm trong phần chung được tô đậm.

::: figure fig:sets-opening {fig=f1-sets-opening width=0.6}
Các ước của 12 (tập $A$) và các ước của 18 (tập $B$). Phần chung được tô đậm chứa các số thuộc cả hai tập, $\{1, 2, 3, 6\}$: đó là các ước của 6.
:::

Một bộ sưu tập các đối tượng mà ta xem như một đối tượng duy nhất là một tập hợp. Tập hợp là ngôn ngữ chung của toán học. Một đường thẳng trong mặt phẳng là một tập hợp các điểm, các nghiệm của một phương trình tạo thành một tập hợp, và trong hai chương tiếp theo, một hàm và một quan hệ sẽ là các tập hợp gồm các cặp. Chương này cho bạn các từ và các ký hiệu của ngôn ngữ đó: phần tử, tập con, hợp, giao, hiệu và phần bù. Chương này cũng cho bạn một phương pháp chứng minh mà bạn sẽ dùng trong suốt phần còn lại của cuốn sách. Để chứng minh hai tập hợp bằng nhau, bạn lấy một phần tử của tập này và chỉ ra rằng nó thuộc tập kia, rồi bạn làm như vậy theo chiều ngược lại. Mỗi bước của một chứng minh như thế dùng logic của các Chương 1 đến 3: “và”, “hoặc”, “không”, “nếu thì” và các lượng từ. Chương kết thúc bằng một lời cảnh báo. Không phải bộ sưu tập nào ta mô tả được cũng là một tập hợp, và năm 1901 Bertrand Russell đã tìm ra một mô tả dẫn tới mâu thuẫn.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một tập hợp bằng cách liệt kê các phần tử của nó và bằng một tính chất, và xác định một đối tượng có là phần tử của một tập hợp hay không;
- phân biệt “là phần tử của” với “là tập con của”;
- chứng minh một tập hợp là tập con của một tập hợp khác, và chứng minh hai tập hợp bằng nhau bằng cách chỉ ra hai bao hàm;
- tính hợp, giao, hiệu và phần bù, và vẽ chúng bằng biểu đồ Venn;
- chứng minh các luật của tập hợp, chẳng hạn các luật phân phối và các luật De Morgan, từ các luật của logic;
- tính hợp và giao của một họ vô hạn các khoảng;
- liệt kê các tập con của một tập hợp nhỏ, và đếm các tập con và các cặp có thứ tự của các tập hữu hạn;
- giải thích nghịch lý Russell và cách toán học tránh nó.

## Kiến thức cần có

Bạn cần logic của Chương 1: các phép nối “và”, “hoặc” và “không”, phép kéo theo “nếu $P$ thì $Q$”, phép tương đương “$P$ khi và chỉ khi $Q$”, và các luật De Morgan cho mệnh đề. Từ Chương 2, bạn cần các lượng từ “với mọi” và “tồn tại”, cùng phủ định của các mệnh đề có lượng từ. Từ Chương 3, bạn cần chứng minh trực tiếp, chứng minh bằng phản chứng và phản ví dụ. Từ chương trình phổ thông, bạn cần các số nguyên, các số hữu tỉ và các số thực, các khoảng trên trục số, và tập nghiệm của các phương trình.
