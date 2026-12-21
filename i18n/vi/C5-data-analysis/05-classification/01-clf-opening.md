---
title: "Lành tính hay ác tính"
source: content/C5-data-analysis/05-classification/01-clf-opening.md
source_hash: "f7b10664"
translator: agent
reviewed_by: ""
---

Dữ liệu chẩn đoán Wisconsin của Street, Wolberg và Mangasarian mô tả 569 khối u vú, gồm 212 khối u ác tính và 357 khối u lành tính [@street1993]. Một cây kim nhỏ lấy tế bào từ mỗi khối u, và một chương trình đo các nhân tế bào trên một ảnh chụp. Có 10 đại lượng, chẳng hạn bán kính, kết cấu, diện tích và số điểm lõm, một thước đo số phần lõm trên đường viền. Với mỗi đại lượng, dữ liệu cho giá trị trung bình trên các nhân, sai số chuẩn và trung bình của ba giá trị lớn nhất. Vậy mỗi khối u có 30 số đo. Phần lớn chương dùng 10 giá trị trung bình; @sec:clf-logistic và @sec:clf-irls dùng thêm cả 30 số đo.

## Bộ phân loại và lỗi kiểm tra

Giả sử các lớp là $1, \dots, K$. Một bộ phân loại là một hàm $g$ từ $\mathbb{R}^p$ vào $\{1, \dots, K\}$: nó gán lớp $g(x)$ cho các số đo $x$. Với các khối u thì $K = 2$, và ta ký hiệu lớp ác tính là 1 và lớp lành tính là 0. Một phương pháp dựng $g$ từ dữ liệu huấn luyện $(x_1, y_1), \dots, (x_n, y_n)$, trong đó $y_i$ là lớp của $x_i$.

Lỗi của $g$ trên chính dữ liệu huấn luyện của nó là lạc quan. Quy tắc chép lớp của điểm huấn luyện gần nhất không mắc lỗi nào trên dữ liệu huấn luyện, nhưng nó mắc 14 lỗi trên các khối u mới (@sec:clf-knn). Vì vậy ta để riêng ra một tập kiểm tra. Ta xáo trộn 569 khối u bằng phương pháp của Fisher và Yates với bộ sinh của Chương 7 và hạt giống 20261111. 169 khối u đầu tiên tạo thành tập kiểm tra, với 59 khối u ác tính, và 400 khối u còn lại tạo thành tập huấn luyện, với 153 khối u ác tính. Đây là cách chia của Chương 11. Mỗi số đo được chuẩn hóa bằng trung bình và độ lệch chuẩn của 400 khối u huấn luyện (@def:dmx-standardized). Lỗi kiểm tra của một bộ phân loại là số khối u kiểm tra mà nó gán vào sai lớp, và tỉ lệ lỗi kiểm tra là số đó chia cho 169.

## Một quy tắc với một số đo

Quy tắc đơn giản nhất so sánh một số đo với một ngưỡng. Trong 10 giá trị trung bình, số điểm lõm trung bình tách các khối u huấn luyện tốt nhất. Quy tắc “ác tính khi số điểm lõm trung bình vượt quá 0.04846” mắc 37 lỗi trên 400 khối u huấn luyện. Không ngưỡng nào khác trên bất kỳ giá trị nào trong 10 giá trị trung bình mắc ít lỗi hơn. @fig:clf-opening vẽ ngưỡng này bằng một đường nét đứt.

Trên 169 khối u kiểm tra, quy tắc mắc 13 lỗi. Các lỗi này có hai loại. Một bảng đếm các điểm kiểm tra của mỗi lớp theo lớp mà quy tắc gán cho chúng là **ma trận nhầm lẫn** của quy tắc. Với quy tắc này, bảng đó là:

| lớp thật | gọi là ác tính | gọi là lành tính | tổng |
| --- | --- | --- | --- |
| ác tính | 56 | 3 | 59 |
| lành tính | 10 | 100 | 110 |

10 khối u lành tính bị gọi là ác tính là các [[false-positive|dương tính giả]], và 3 khối u ác tính bị gọi là lành tính là các âm tính giả. Một dương tính giả dẫn tới thêm xét nghiệm; một âm tính giả để một ca ung thư không được điều trị. Vì vậy hai loại lỗi có chi phí khác nhau, và @sec:clf-bayes dời ngưỡng cho chúng. @sec:clf-roc theo dõi hai loại lỗi khi ngưỡng dịch chuyển.

Phần còn lại của chương dùng cả 10 giá trị trung bình cùng lúc. Số lỗi đạt được trên cùng tập kiểm tra là 9 với phân tích biệt thức tuyến tính, 10 với phân tích biệt thức bậc hai, 12 với mô hình logistic và 10 với 15 láng giềng gần nhất. Với cả 30 số đo và một số hạng phạt nhỏ, mô hình logistic mắc 2 lỗi (@sec:clf-irls).

::: check chk:clf-opening
1. Quy tắc của đường nét đứt phân loại đúng bao nhiêu phần các khối u huấn luyện? Bao nhiêu phần các khối u kiểm tra?
2. Tập kiểm tra có 59 khối u ác tính trong 169 khối u. Quy tắc “luôn lành tính” mắc bao nhiêu lỗi trên tập đó?
3. Vì sao không được chọn ngưỡng sao cho mắc ít lỗi nhất trên tập kiểm tra?
:::
