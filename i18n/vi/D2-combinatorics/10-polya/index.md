---
title: "Đếm sai khác đối xứng: bổ đề Burnside và định lý Pólya"
source: content/D2-combinatorics/10-polya/index.md
source_hash: "95233e85"
translator: agent
reviewed_by: ""
---

Tô mỗi mặt của một hình lập phương màu đen hoặc màu trắng. Có $2^6 = 64$ cách làm như vậy, nhưng nhiều cách trong số đó chỉ là cùng một hình lập phương được xoay trong tay bạn. Sai khác một phép quay chỉ có 10 cách, và @fig:pol-opening cho thấy tất cả chúng. Các số đếm theo số mặt đen là $1, 1, 2, 2, 2, 1, 1$. Phép chia không tìm ra chúng: $64/24$ thậm chí không phải là một số nguyên, vì một số hình lập phương trông như cũ sau một phép quay còn những hình khác thì không.

::: figure fig:pol-opening {fig=d2-pol-opening width=1.0}
10 cách tô các mặt của một hình lập phương bằng hai màu, sai khác một phép quay, mỗi cách vẽ thành một hình lập phương trải phẳng. Chúng được sắp theo số mặt đen, từ 0 đến 6. Các cách tô có 2, 3 và 4 mặt đen mỗi loại có hai kiểu, và các khung tô màu đánh dấu chúng. Với 2 mặt đen, các mặt đối diện hoặc kề nhau. Với 3 mặt đen, chúng gặp nhau tại một đỉnh hoặc tạo thành một dải.
:::

Chương này đếm các đối tượng sai khác một nhóm các phép đối xứng. Công cụ đầu tiên là bổ đề Burnside: số các lớp bằng trung bình số các đối tượng mà một phép đối xứng giữ cố định. Một phép quay của hình lập phương giữ cố định một cách tô khi và chỉ khi cách tô là hằng trên mỗi chu trình của phép quay trên các mặt. Vậy phép đếm chỉ cần cấu trúc chu trình của mỗi phép quay, và chỉ số chu trình của Pólya gom cấu trúc này vào một đa thức. Khi đó định lý Pólya đếm các lớp theo số lượng của mỗi màu, như trong hàng của @fig:pol-opening.

Cùng phương pháp đó đếm các vòng cổ và vòng tay, các đồ thị trên $n$ đỉnh sai khác đẳng cấu và các đồng phân của các ankan. Chương 7 đã gặp hai trường hợp của nó, trong phép dựng vòng và trong phép đếm các cây có gốc. Ở đây nhóm là tùy ý, và phép dựng đa tập của Chương 7 hóa ra là chỉ số chu trình của nhóm đối xứng.

## Mục tiêu

Học xong chương này, bạn có thể:

- làm việc với một nhóm các hoán vị, các quỹ đạo và các nhóm con ổn định của nó, và dùng định lý quỹ đạo-nhóm con ổn định;
- đếm các lớp của một tập hợp dưới một nhóm bằng bổ đề Burnside, và đếm các vòng cổ và vòng tay;
- tính chỉ số chu trình của các nhóm cyclic, nhị diện và đối xứng và của các phép quay của một hình lập phương;
- đếm các cách tô màu sai khác một nhóm theo số lượng của mỗi màu bằng định lý Pólya;
- đếm các đồ thị trên $n$ đỉnh sai khác đẳng cấu, theo số cạnh;
- đếm các cây có gốc, các ankan và các ancol bằng chỉ số chu trình của nhóm đối xứng.

## Kiến thức cần có

Từ D1 bạn cần [[permutation|các hoán vị]] (Chương 2), [[cycle-decomposition|phân tích chu trình]] của chúng (Chương 8), [[graph-isomorphism|các đồ thị đẳng cấu]] (Chương 9) và [[rooted-tree|cây có gốc]] (Chương 11). Từ F1 bạn cần [[euler-phi|hàm phi Euler]] và [[fermat-little-theorem|định lý Fermat nhỏ]]. Từ cuốn sách này bạn cần [[multiset-construction|phép dựng đa tập]] và [[cycle-construction|phép dựng vòng]] của Chương 7, công thức mũ của Chương 8 và [[lyndon-word|các từ Lyndon]] của Chương 9. Chương không giả định kiến thức lý thuyết nhóm nào: nó chứng minh một vài sự kiện về các nhóm hoán vị mà nó dùng.
