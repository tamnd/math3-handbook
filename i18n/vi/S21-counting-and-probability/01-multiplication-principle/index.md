---
title: "Lập danh sách, rồi nhân: quy tắc nhân"
source: content/S21-counting-and-probability/01-multiplication-principle/index.md
source_hash: "b1cf9290"
translator: agent
reviewed_by: ""
---

Một quán cà phê nhỏ phục vụ bữa ăn gồm ba món. Có 2 món khai vị: súp hoặc salad. Có 3 món chính: cá, gà hoặc cơm. Có 2 món tráng miệng: trái cây hoặc bánh ngọt. Một bữa ăn gồm một món khai vị, một món chính và một món tráng miệng. Bạn có thể gọi bao nhiêu bữa ăn khác nhau?

::: figure fig:mpr-opening {fig=s21-mpr-opening width=1}
Sơ đồ cây của các bữa ăn. Các nhánh đầu tiên cho món khai vị, các nhánh tiếp theo cho món chính, và các nhánh cuối cùng cho món tráng miệng. Mỗi đường đi từ gốc đến một lá là một bữa ăn, và có 12 lá.
:::

Bạn có thể liệt kê các bữa ăn, như sơ đồ cây ở @fig:mpr-opening. Mỗi đường đi từ trái sang phải là một bữa ăn. Cây có 2 nhánh lúc bắt đầu, 3 nhánh sau mỗi món khai vị và 2 nhánh sau mỗi món chính. Vậy nó có $2 \cdot 3 = 6$ đường đi sau hai món và $6 \cdot 2 = 12$ lá ở cuối. Trong chương này, ta biến nhận xét đó thành một quy tắc, và dùng quy tắc đó để đếm những đối tượng quá nhiều để liệt kê, chẳng hạn các mật khẩu gồm 8 ký tự.

::: note {for=teachers}
@sec:mpr-lists yêu cầu lập danh sách cẩn thận theo một thứ tự cố định, với sơ đồ cây và bảng từ S13. @sec:mpr-product phát biểu và chứng minh quy tắc nhân, trước hết cho hai giai đoạn bằng một hình chữ nhật gồm các chấm, rồi cho số giai đoạn bất kỳ. @sec:mpr-addition đưa ra quy tắc cộng và chia một phép đếm thành các trường hợp. @sec:mpr-words đếm các xâu và các tập con, và chứng minh rằng một tập hợp có $n$ phần tử có $2^n$ tập con, bằng một phép ghép với các xâu gồm các chữ Y và N. Phép ghép này là phép ghép đầu tiên trong nhiều phép ghép của cuốn sách. Lỗi thường gặp của chương là nhân khi số cách chọn ở một giai đoạn phụ thuộc vào một lựa chọn trước đó. Hãy yêu cầu học sinh nói to “với mỗi lựa chọn thứ nhất, có ... lựa chọn thứ hai” trước khi nhân.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. lập danh sách mọi đối tượng của một phép đếm nhỏ, theo một thứ tự không bỏ sót và không lặp lại đối tượng nào;
2. đếm các kết quả của những lựa chọn thực hiện lần lượt bằng quy tắc nhân;
3. chia một phép đếm thành các trường hợp không chồng lên nhau, rồi cộng các trường hợp;
4. đếm các xâu có độ dài cho trước từ một tập ký hiệu cho trước;
5. đếm các tập con của một tập hữu hạn.

## Những gì bạn cần

Từ S13, Chương 9, bạn cần [[tree-diagram|sơ đồ cây]] và [[table-of-outcomes|bảng kết quả]] của một [[two-stage-experiment]]. Từ S15, Chương 1, bạn cần các [[power|lũy thừa]] như $2^{10}$ và $10^6$. Từ S11, Chương 5, bạn cần cách viết tập hợp trong dấu ngoặc nhọn, như $\{2, 4, 6\}$. Phép chứng minh quy nạp từ S20, Chương 8, xuất hiện một lần.
