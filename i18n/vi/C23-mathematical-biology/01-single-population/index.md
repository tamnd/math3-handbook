---
title: Sự tăng trưởng của một quần thể
source: content/C23-mathematical-biology/01-single-population/index.md
source_hash: "124ab61c"
translator: agent
reviewed_by: ""
---

Năm 1920, hai nhà khoa học vẽ một đường cong qua ba số liệu điều tra dân số của Hoa Kỳ. Từ đó họ đọc ra một giới hạn cho sự tăng trưởng của đất nước này. Năm mươi năm sau, dân số vượt qua giới hạn ấy. Chương này hỏi một đường cong như vậy có thể và không thể cho bạn biết điều gì. Chương xét một loài ở một nơi. Tốc độ tăng trưởng có thể phụ thuộc vào cỡ của quần thể, vào mùa, vào quá khứ, hoặc vào sự ngẫu nhiên.

Mỗi mô hình của chương có một con số hoặc một đường cong quyết định số phận của nó. Với phương trình logistic, đó là sức chứa $K$. Với việc khai thác, đó là sản lượng lớn nhất $rK/4$. Với sự bùng phát của một loài côn trùng, đó là một đường gấp có điểm lùi. Với một quần thể có các thế hệ tách rời, đó là tốc độ tăng trưởng $r = 2$, còn với một quần thể có độ trễ, đó là tích $r\tau$. Với một quần thể chỉ có vài cá thể, đó là tỉ số giữa tốc độ chết và tốc độ sinh (@fig:popu-census cho thấy con số đầu tiên trong các con số này).

::: figure fig:popu-census {fig=c23-popu-census width=0.8}
Số liệu điều tra dân số của Hoa Kỳ từ 1790 đến 1990, tính bằng triệu, và đường cong logistic qua các số liệu của 1790, 1850 và 1910. Đường nét đứt là giới hạn $K = 197.27$ của đường cong. Số liệu lấy từ [@census2002, page A-1].
:::

## Mục tiêu

Sau chương này, bạn có thể:

- khớp một đường cong logistic với ba số liệu, nói giới hạn của nó có nghĩa gì và nó bỏ qua điều gì;
- chứng minh rằng một tốc độ tăng trưởng bình quân đầu cá thể giảm theo cỡ quần thể cho một sức chứa ổn định, và xử lý một ngưỡng Allee;
- so sánh hạn ngạch cố định với cường độ khai thác cố định trong nghề cá, và tính thời gian sụp đổ của một nghề cá có hạn ngạch quá lớn;
- tìm đường gấp và điểm lùi của mô hình sâu cuốn chồi vân sam, và giải thích một đợt bùng phát như một bước nhảy giữa hai điểm cân bằng;
- chứng minh rằng một quần thể logistic trong một môi trường tuần hoàn có đúng một nghiệm tuần hoàn hút mọi nghiệm khác;
- chứng minh tính ổn định toàn cục cho ánh xạ Ricker tới $r = 2$ và cho phương trình có trễ Hutchinson tới $r\tau = 1$;
- tính xác suất để một quần thể nhỏ bị tuyệt chủng, và thời gian trung bình tới lúc tuyệt chủng.

## Kiến thức cần có

Từ N4 bạn cần [[phase-line|đường pha]] của một [[autonomous-equation|phương trình ôtônôm]] (Mục 1.5) và sự tồn tại nghiệm theo Picard và Lindelöf. Từ N10 bạn cần [[flip-bifurcation|rẽ nhánh nhân đôi chu kỳ]] của một ánh xạ. Từ P4 bạn cần [[continuous-time-markov-chain|xích Markov thời gian liên tục]], sự bùng nổ của nó và [[kolmogorov-backward-equation|phương trình lùi]] của nó (Chương 6), và từ P1 bài toán phá sản của con bạc. [[logistic-equation|Phương trình logistic]] của N1 là ví dụ đầu tiên.
