---
title: Nhóm tự do và phép trình bày nhóm
source: content/A3-groups/11-free-groups/index.md
source_hash: "8f838f73"
translator: agent
reviewed_by: ""
---

Lấy hai chữ cái $a$ và $b$, và nhân chúng với nhau mà không có quy tắc nào cả ngoài $a a^{-1} = a^{-1} a = e$ và $b b^{-1} = b^{-1} b = e$. Các tích $ab$ và $ba$ khác nhau, $a^2 b$ và $b a^2$ khác nhau, và không có từ nào bằng $e$ trừ khi nó triệt tiêu hết. Đồ thị Cayley của nhóm này là một cây: từ mỗi phần tử, bốn cạnh dẫn tới bốn phần tử mới, và không có đường đi nào quay về mà không đi ngược lại các bước của nó. @fig:pres-opening vẽ năm tầng đầu tiên của cây.

::: figure fig:pres-opening {fig=a3-pres-opening width=0.6}
Đồ thị Cayley của nhóm tự do trên $a$ và $b$. Các cạnh nằm ngang mang nhãn $a$, các cạnh thẳng đứng mang nhãn $b$, và bước đi giảm một nửa ở mỗi tầng để các nhánh không gặp nhau. Có $4 \cdot 3^{n-1}$ phần tử ở khoảng cách $n$ từ $e$.
:::

Nhóm này là nhóm tự do $F_2$. Mọi nhóm có hai phần tử sinh đều là một nhóm thương của nó, và bạn được một nhóm cụ thể bằng cách thêm các quy tắc như $a^n = e$ hoặc $ab = ba$. Một danh sách các phần tử sinh và các quy tắc là một phép trình bày, và đó là cách ngắn nhất để viết ra hầu hết các nhóm. Chương này xây dựng các nhóm tự do, định nghĩa phép trình bày, và tìm cấp của một nhóm được trình bày bằng phương pháp của Todd và Coxeter. Ta chứng minh rằng các nhóm con của một nhóm tự do là tự do, và ta kết thúc với một giới hạn: không có thuật toán nào quyết định được sự bằng nhau của các từ trong mọi nhóm được trình bày.

## Mục tiêu

Sau chương này, bạn có thể:

- rút gọn một từ gồm các chữ cái và nghịch đảo của chúng, và giải thích vì sao kết quả không phụ thuộc vào thứ tự các phép triệt tiêu;
- mô tả nhóm tự do trên một tập bằng các từ rút gọn của nó và bằng tính chất phổ dụng của nó;
- đọc một phép trình bày, chứng minh rằng một nhóm cho trước có một phép trình bày cho trước, và tìm phép trình bày của $D_n$, $\mathbb{Z}^2$ và $Q_8$;
- chạy thuật toán liệt kê lớp kề bằng tay trên một phép trình bày nhỏ, và bằng chương trình trên một phép trình bày lớn hơn;
- tìm các phần tử sinh tự do của một nhóm con có chỉ số hữu hạn trong một nhóm tự do từ đồ thị Schreier của nó, và tính hạng của nó;
- phát biểu những gì đã biết về bài toán từ, và đọc phép trình bày của nhóm bện trên ba sợi.

## Kiến thức cần có

Từ Chương 2, bạn cần [[subgroup-generated|các nhóm con sinh bởi]] và các từ theo các phần tử sinh (@prop:cos-words), [[cayley-graph|các đồ thị Cayley]] (@def:cos-cayley-graph) và nhóm quaternion (@def:cos-quaternion). Từ Chương 3, bạn cần [[normal-subgroup|các nhóm con chuẩn tắc]], các nhóm thương và các ánh xạ đi ra từ một nhóm thương (@prop:hom-universal, @thm:hom-first-isomorphism), và nhóm abel hóa (@prop:hom-abelianization). Từ Chương 4, bạn cần [[group-action|các tác động]] và định lý quỹ đạo-nhóm con ổn định (@thm:act-orbit-stabilizer). Từ Chương 8, bạn cần các nhóm abel tự do và hạng của chúng (@def:fab-free-abelian, @thm:fab-rank-invariant).
