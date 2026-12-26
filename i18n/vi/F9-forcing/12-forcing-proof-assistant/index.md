---
title: "Forcing trong một trợ lý chứng minh"
source: content/F9-forcing/12-forcing-proof-assistant/index.md
source_hash: "33365f9d"
translator: agent
reviewed_by: ""
---

Trong một chứng minh của định lý Cohen có nhiều chỗ mà bạn phải tin người viết. Công thức này có tuyệt đối đối với mô hình này không? Tên này có thuộc $M$ không? Thể hiện này của tiên đề thay thế có đúng trong mô hình đó không? Một *trợ lý chứng minh* là một chương trình không tin ai cả. Bạn viết mỗi định nghĩa và mỗi chứng minh bằng ngôn ngữ của chương trình, và chương trình kiểm tra từng bước.

Jesse Han và Floris van Doorn đã đưa tính độc lập của giả thuyết continuum cho một chương trình như vậy, là Lean 3, và công bố chứng minh vào năm 2020. Emmanuel Gunther, Miguel Pagano, Pedro Sánchez Terraf và Matías Steinberg đã dựng hai mô hình của một chứng minh như vậy, là các mô hình bắc cầu đếm được, một mô hình có CH và một mô hình không có CH, trong một chương trình khác, là Isabelle/ZF. Chương này giải thích cả hai dự án. Bạn không cần có kinh nghiệm với trợ lý chứng minh. Các đoạn Lean 4 là những ví dụ ngắn đặt bên cạnh phần toán học.

Công việc này có ba lớp, như @fig:fpax-opening cho thấy. Lớp thấp nhất là logic của chương trình, một *lý thuyết kiểu*. Trong lý thuyết đó, ta dựng các mô hình từ những cây có tính chất như các tập hợp, và ta dựng lý thuyết ZFC, trong đó các công thức và các chứng minh là dữ liệu. Một định lý về tính đúng đắn nối hai lớp trên với nhau.

::: figure fig:fpax-opening {fig=f9-fpax-opening width=0.95}
Ba lớp. Lý thuyết kiểu ở dưới cùng là ngôn ngữ của chương trình kiểm tra. Tính đúng đắn dẫn từ một chứng minh trong ZFC đến một phát biểu về các mô hình.
:::

Một thay đổi trong phương pháp làm cho công việc ngắn hơn. Các mô hình trong chứng minh bằng Lean không có bộ lọc $G$ và không có mô hình đếm được $M$. Mỗi câu nhận một *giá trị* trong một đại số Boole đầy đủ, và giá trị của CH là $0$. Vậy chương này cũng là một chứng minh thứ hai của định lý Cohen, và bạn có thể đọc nó dù không quan tâm đến máy tính.

Các Mục từ 12.1 đến 12.3 cho biết ta phải khai báo những gì với chương trình, rồi dựng các tập hợp như các cây và các công thức như dữ liệu. Trong Mục 12.4, các cây nhận giá trị trong một đại số Boole. Mục 12.5 chứng minh rằng mỗi tiên đề của ZFC có giá trị $1$, và Mục 12.6 cho CH giá trị $0$. Mục 12.7 nói về công việc trong Isabelle, và Mục 12.8 là một thư viện nhỏ trong Lean 4 để bạn sửa đổi. Mục 12.9 liệt kê những định lý nào của cuốn này đã được máy kiểm tra.

## Mục tiêu

Sau chương này bạn có thể:

- nói câu “CH độc lập với ZFC” có nghĩa gì đối với một chương trình chỉ biết các kiểu và các hạng thức;
- vẽ một tập hợp thành một cây, và quyết định xem hai cây có là cùng một tập hợp hay không;
- viết một công thức và một phép suy dẫn dưới dạng dữ liệu, và phát biểu tính độc lập của CH trong Lean;
- tính các giá trị Boole của $\sigma = \tau$ và $\sigma \in \tau$ với các tên hữu hạn;
- chứng minh rằng các tiên đề của ZFC có giá trị $1$, bằng cái tên mà mỗi tiên đề cần đến;
- chứng minh rằng CH có giá trị $0$ đối với đại số các tập mở chính quy của $2^{\omega_2 \times \omega}$;
- so sánh con đường dùng giá trị Boole với con đường dùng các mô hình bắc cầu đếm được;
- đọc và mở rộng một chứng minh ngắn về các poset, các tên và các hệ Δ trong Lean 4.

## Kiến thức cần có

- Đại số các tập mở chính quy và bổ sung đầy đủ của một poset (@def:fpos-regular-open, @prop:fpos-regular-open-algebra, @thm:fpos-completion).
- Các tên, quan hệ $\Vdash^*$ và giá trị Boole (@def:fnam-name, @def:fnam-star, @def:fnam-boolean-value).
- Điều kiện xích đếm được và định lý Cohen (@prop:cnch-ccc, @thm:cnch-not-ch, @thm:cnch-independence).
- Từ F2: các phép suy dẫn và tính đúng đắn (@def:fnd-derivable, @thm:fnd-soundness). Từ F3: các tiên đề của ZFC (@def:zfc-zfc) và các tiền tập hợp (@def:stl-pre-set).
