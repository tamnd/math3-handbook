---
title: "Dàn và học với lỗi"
source: content/C9-cryptography/10-learning-with-errors/index.md
source_hash: "94aedf42"
translator: agent
reviewed_by: ""
---

Trên một máy tính lượng tử đủ lớn để dùng được, thuật toán Shor sẽ phá mọi hệ khóa công khai của Phần II. Chương này xây dựng mật mã khóa công khai trên một bài toán khác: tìm một vectơ ngắn trong một dàn. Một dàn được mô tả dễ dàng bằng một cơ sở, và @fig:latw-bases cho thấy hai cơ sở của cùng một dàn trong mặt phẳng. Với cơ sở tốt, các vectơ ngắn hiện ra ngay trước mắt. Với cơ sở xấu, chúng bị giấu đi, và trong số chiều $500$, mọi thuật toán đã biết đều cần một thời gian khổng lồ để tìm ra chúng.

::: figure fig:latw-bases {fig=c9-latw-bases width=1.0}
Dàn xuyên suốt $y \equiv 3x \pmod{11}$ với cơ sở tốt $(1, 3)$, $(3, -2)$ và ô của nó (màu nhấn), và cơ sở xấu $(23, 14)$, $(37, 23)$ và ô của nó (màu mực). Cả hai ô đều có diện tích $11$. Ô mảnh thì dài, và nhiều điểm của dàn nằm gần nó.
:::

Chương này biến khoảng cách giữa hai cơ sở đó thành mật mã. Chương đo các vectơ ngắn bằng định lý Minkowski và tìm chúng, sai khác một thừa số mũ, bằng thuật toán LLL. Sau đó chương định nghĩa hai bài toán trên các đầu vào ngẫu nhiên, bài toán nghiệm nguyên ngắn và học với lỗi, và xây dựng hệ mã hóa Regev trên bài toán thứ hai. Cột mốc của cuốn sách là định lý Regev: một thuật toán phá được lược đồ sẽ cho một thuật toán lượng tử giải các bài toán dàn trên mọi dàn, chứ không chỉ trên các dàn ngẫu nhiên. Phân phối Gauss trên dàn là công cụ của chứng minh.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định xem hai cơ sở có sinh ra cùng một dàn không, tính định thức và dàn đối ngẫu của dàn, và chặn vectơ ngắn nhất của dàn bằng định lý Minkowski;
- chạy bằng tay thuật toán LLL và thuật toán mặt phẳng gần nhất trong số chiều nhỏ, và chứng minh các bảo đảm của chúng;
- tìm lại khóa của một người ký có các số dùng một lần quá ngắn, bằng một dàn và LLL;
- định nghĩa SIS và LWE, chứng minh rằng một hàm băm xây dựng từ SIS có tính kháng va chạm, và chứng minh rằng dạng tìm kiếm và dạng quyết định của LWE tương đương nhau khi môđun là số nguyên tố;
- mã hóa và giải mã bằng lược đồ của Regev, chọn các tham số để lược đồ luôn giải mã đúng, và chứng minh độ an toàn của lược đồ từ dạng quyết định của LWE bằng bổ đề băm phần dư;
- tính các tổng Gauss trên một dàn, và dùng tham số làm trơn để chỉ ra rằng một phân phối Gauss theo môđun một dàn gần như đều;
- phát biểu định lý Regev về trường hợp xấu nhất, theo dõi các bước của chứng minh, và đếm số bước của phép lặp với các tham số cho trước.

## Kiến thức cần có

Từ Chương 1 bạn cần lợi thế và bộ phân biệt (@def:secd-distinguisher, @prop:secd-tv-optimal), lập luận lai (@thm:secd-hybrid), các [[negligible-function|hàm không đáng kể]] (@def:secd-negligible) và các phép quy dẫn (@def:secd-reduction). Từ A1 bạn cần [[determinant|định thức]] như một thể tích (@thm:det-volume) và [[gram-schmidt|quá trình Gram-Schmidt]] (@alg:gram-schmidt, @thm:gram-schmidt). Từ A3 bạn cần hai điều: một ma trận nguyên có định thức $\pm 1$ có ma trận nghịch đảo nguyên (@prop:fab-unimodular), và chỉ số của một nhóm con của $\mathbb{Z}^n$ là một định thức (@prop:fab-index-det). Từ P1 bạn cần cận hợp (@thm:union-bound), bất đẳng thức Hoeffding (@thm:hoeffding), [[total-variation-distance|khoảng cách biến phân toàn phần]] (@def:total-variation) và [[normal-distribution|phân phối chuẩn]] (@def:normal-law). Từ N5 bạn cần [[theta-function|hàm theta]] (@def:gz-theta, @prop:gz-theta), và từ T4 bạn cần chữ ký [[ecdsa|ECDSA]] (@def:eccr-ecdsa, @prop:eccr-nonce-reuse). Mục về phân phối Gauss phát biểu công thức tổng Poisson, và hai mục Liên kết ở cuối chương chỉ đến chứng minh của công thức này trong N8 và đến hình học số trong T2. Bạn không cần mục nào trong hai mục đó để đọc chương.
