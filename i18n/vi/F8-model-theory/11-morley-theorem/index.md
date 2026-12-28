---
title: "Định lý phạm trù của Morley"
source: content/F8-model-theory/11-morley-theorem/index.md
source_hash: "9c2e5181"
translator: agent
reviewed_by: ""
---

Lấy hai không gian vectơ trên $\mathbb{Q}$ đều có $\aleph_1$ phần tử. Mỗi cơ sở của chúng phải có $\aleph_1$ phần tử, nên một song ánh giữa hai cơ sở cho ta một đẳng cấu. Vậy có đúng một không gian như thế, và ở mỗi cỡ lớn hơn cũng vậy. Với các thứ tự trù mật không có điểm đầu mút, kết quả đếm lại ngược lại. Có đúng một thứ tự đếm được, và ở mỗi cỡ không đếm được, số các thứ tự là lớn nhất có thể. @fig:mcat-opening đếm các mô hình của năm lý thuyết ở năm cỡ.

::: figure fig:mcat-opening {fig=f8-mcat-opening width=0.95}
Số mô hình, sai khác một đẳng cấu, của năm lý thuyết đầy đủ trong một ngôn ngữ đếm được, ở năm cỡ vô hạn. Các hàng lần lượt là các tập vô hạn, các không gian vectơ trên $\mathbb{Q}$, các trường đóng đại số có đặc số $0$, các quan hệ tương đương có đúng hai lớp và cả hai lớp đều vô hạn, và các thứ tự trù mật không có điểm đầu mút. Các cỡ lớn hơn $\aleph_\omega$ không có trong hình.
:::

Hãy đọc mỗi hàng từ cột thứ hai trở đi. Nếu một ô là $1$, thì mọi ô đều là $1$. Không hàng nào bắt đầu bằng $1, 1, 1$ rồi về sau có một số $2$. Năm 1954, Łoś hỏi đây có phải là một quy luật không, và Morley đã chứng minh điều đó trong luận án năm 1962 của ông. Nếu một lý thuyết đầy đủ trong một ngôn ngữ đếm được có đúng một mô hình ở *một* cỡ không đếm được nào đó, thì nó có đúng một mô hình ở *mọi* cỡ không đếm được.

Định lý nói về các số đếm, nhưng chứng minh của nó tìm ra một lý do. Trong mỗi mô hình của một lý thuyết như vậy có một tập cực tiểu mạnh, với các cơ sở và số chiều như trong Chương 10. Cả mô hình được dựng lên từ tập này theo đúng một cách. Vậy số chiều của một tập định nghĩa được quyết định mô hình. Chứng minh trong chương này đi theo con đường đó, con đường của Baldwin và Lachlan.

Mục 11.1 giải thích bảng và bốn bước của chứng minh. Mục 11.2 dựng các mô hình lớn có ít kiểu, và từ đó Mục 11.3 kết luận rằng lý thuyết là ω-ổn định. Mục 11.4 dựng các mô hình nguyên tố trên các tập. Mục 11.5 và 11.6 chỉ ra rằng không tập định nghĩa được vô hạn nào có thể giữ cỡ nhỏ trong khi mô hình lớn lên. Mục 11.7 tìm một tập cực tiểu mạnh, và Mục 11.8 ghép các phần lại với nhau. Mục 11.9 đếm các mô hình đếm được và điểm qua các câu hỏi mà định lý Morley đã gợi ra.

## Mục tiêu

Sau chương này bạn có thể:

1. đếm các mô hình của những lý thuyết đơn giản theo từng cỡ;
2. dựng một mô hình từ một dãy không phân biệt được, và đếm các kiểu trong mô hình ấy;
3. dựng một mô hình nguyên tố trên một tập theo từng bước, và mở rộng các ánh xạ dọc theo các bước này;
4. nhận ra một cặp Vaught, và dùng cặp ấy để dựng một mô hình lớn có một tập định nghĩa được vô hạn đếm được;
5. tìm một công thức cực tiểu mạnh trong một lý thuyết không có cặp Vaught;
6. chứng minh định lý Morley, và giải thích mỗi bước trong bốn bước của chứng minh đóng góp điều gì.

## Kiến thức cần có

Từ F2, bạn cần [[compactness-theorem|tính compact]] (@thm:lsk-compactness) và tiêu chuẩn Tarski-Vaught (@thm:lsk-tarski-vaught). Từ F3, bạn cần [[ordinal|số thứ tự]] cùng với phép đệ quy (@thm:tfr-recursion) và tích của các bản số vô hạn (@thm:crd-hessenberg). Từ Chương 1, bạn cần [[partial-elementary-map|các ánh xạ sơ cấp bộ phận]] (@def:mstr-partial-elementary), các xích sơ cấp (@thm:mstr-elementary-chain) và các cấu trúc con sơ cấp có cỡ cho trước (@thm:mstr-downward). Từ Chương 2, bạn cần [[indiscernible-sequence|các dãy không phân biệt được]] (@thm:cpct-indiscernibles). Từ Chương 7 và Chương 8, bạn cần [[complete-type|các kiểu]] và cách thực hiện chúng (@prop:mtyp-realize), [[homogeneous-model|các mô hình thuần nhất]] (@prop:mtyp-homogeneous-unique) và [[isolated-type|các kiểu cô lập]] (@def:omty-isolated). Từ Chương 10, bạn cần [[morley-rank|hạng Morley]] và bậc, [[omega-stable-theory|các lý thuyết ω-ổn định]] (@thm:morr-totally-transcendental), và số chiều của một [[strongly-minimal-set|tập cực tiểu mạnh]] (@thm:morr-dimension-model).
