---
title: "Dàn trong nhóm Lie: các ví dụ đầu tiên và tiêu chuẩn compact Mahler"
source: content/G12-lie-groups/12-lattices/index.md
source_hash: "e6a46544"
translator: agent
reviewed_by: ""
---

Hãy vẽ một miền có diện tích $A$ trong mặt phẳng. Sau đó chọn ngẫu nhiên một dàn trong số tất cả các dàn có ô diện tích $1$, và đếm các điểm khác không của nó nằm trong miền (@fig:mahl-opening). Trung bình của số này đúng bằng $A$, với mọi miền. Làm thế nào để chọn ngẫu nhiên một dàn, và tại sao lại có một phân phối đều?

::: figure fig:mahl-opening {fig=g12-mahl-opening width=1.0}
Ba dàn ngẫu nhiên có ô với diện tích $1$, và một miền có diện tích $5$. Các chấm lớn là các điểm khác không của dàn nằm trong miền. Số trung bình của chúng trên mọi dàn là $5$.
:::

Các dàn có ô với thể tích $1$ trong $\mathbb{R}^n$ là các điểm của không gian $X_n = SL(n, \mathbb{R})/SL(n, \mathbb{Z})$. Một phân phối đều trên $X_n$ là một độ đo bất biến có khối lượng toàn phần $1$. Nó tồn tại vì nhóm rời rạc $SL(n, \mathbb{Z})$ là lớn trong $SL(n, \mathbb{R})$: nó là một dàn trong nhóm Lie này. Chương này chứng minh định lý đó, và dùng không gian $X_n$ để nghiên cứu các vectơ ngắn, các dạng toàn phương và việc xấp xỉ bằng phân số.

Mục 12.1 làm cho câu hỏi trở nên chính xác. Mục 12.2 định nghĩa dàn trong một nhóm Lie. Các Mục 12.3 và 12.4 chứng minh rằng $SL(2, \mathbb{Z})$ và $SL(n, \mathbb{Z})$ là các dàn, bằng cách rút gọn cơ sở. Mục 12.5 tìm các tập con compact của $X_n$, và Mục 12.6 tìm số điểm trung bình trong một miền. Mục 12.7 dựng một dàn có thương compact. Trong Mục 12.8, các quỹ đạo của một dòng trên $X_2$ đo xem một số thực được xấp xỉ bằng phân số tốt đến mức nào. Mục 12.9 trình bày các thuật toán.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định trong các trường hợp đơn giản một nhóm con rời rạc có là dàn hay không, và tính đối thể tích của nó;
- rút gọn một cơ sở của một dàn phẳng và tìm điểm của nó trong miền modula;
- chứng minh rằng $SL(n, \mathbb{Z})$ là một dàn trong $SL(n, \mathbb{R})$ bằng một tập Siegel;
- dùng tiêu chuẩn Mahler để chỉ ra rằng một tập các dàn có bao đóng compact;
- tính các giá trị trung bình trên các dàn ngẫu nhiên bằng công thức Siegel;
- chuyển một câu hỏi về việc xấp xỉ bằng phân số thành một câu hỏi về một quỹ đạo trong $X_2$.

## Kiến thức cần có

Từ Chương 2: các nhóm con rời rạc của $\mathbb{R}^n$. Từ Chương 3: các thương $G/H$ và các quỹ đạo. Từ Chương 5: độ đo Haar, hàm modula và các độ đo bất biến trên các thương. Từ A4: các nhóm con của $\mathbb{Z}^n$. Từ N6: định lý Tonelli và phép đổi biến. Không cần kết quả nào của các Chương 8 đến 11.
