---
title: "Ghi chú"
source: content/C17-convex-analysis/11-self-concordant-barriers/notes.md
source_hash: "f586bfc8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Nesterov và Nemirovski đưa ra các hàm chắn tự tương hợp [@bubeckeldan2015, Section 2]. Họ xây dựng hàm chắn phổ dụng của một miền lồi, với tham số $O(n)$ [@nemirovski1996, Section 16.2.1]. Bubeck và Eldan thuật lại rằng Güler đã chỉ ra: trên một nón chính thường, hàm chắn phổ dụng bằng $\log n!$ cộng lôgarit của biến đổi Laplace của nón đối ngẫu [@bubeckeldan2015, Section 2.1]. Chúng tôi không mở bài báo của Güler [@guler1996]. Bubeck và Eldan định nghĩa hàm chắn entropy là một hàm liên hợp của lôgarit này [@bubeckeldan2015, Section 2.1]. Họ chứng minh tham số $(1 + \varepsilon_n) n$ với $\varepsilon_n \le 100 \sqrt{\log(n)/n}$ cho mỗi vật thể lồi trong $\mathbb{R}^n$ với $n \ge 80$ [@bubeckeldan2015, Theorem 1]. Họ cũng đưa ra như một kết quả mới rằng trên một nón chính thường, hàm chắn phổ dụng có tham số $n$, nên mỗi vật thể lồi có một $(n + 1)$-hàm chắn [@bubeckeldan2015, Section 2.1]. Họ thuật lại rằng Hildebrand và Fox đã tìm ra các cận này một cách độc lập, với hàm chắn chính tắc. Họ cũng thuật lại rằng Güler đã phỏng đoán cận này từ giữa những năm 1990 [@bubeckeldan2015, Section 2.1 and footnote 1]. Cận của họ cho mômen bậc ba là @lem:scbr-third-moment của chúng ta; họ chứng minh nó bằng phương pháp địa phương hóa, còn ta so sánh với một mật độ mũ. Chewi chứng minh rằng hàm chắn entropy của mỗi vật thể lồi có tham số $n$ [@chewi2023]. Lee và Yue chứng minh điều tương tự cho hàm chắn phổ dụng của mỗi miền lồi chính thường, theo thuật ngữ của họ [@leeyue2021].

## Đi tiếp từ đây

Chương 12 đi theo đường trung tâm của một quy hoạch nón với các hàm chắn của chương này. Từ một độ giảm không quá $\frac19$, tham số $t$ của đường có thể tăng theo thừa số $1 + \frac{5}{36}/(\frac19 + \sqrt\nu)$ sau mỗi bước Newton. Vậy khe đạt tới $\varepsilon$ sau $O(\sqrt\nu \log(\nu/\varepsilon))$ bước. Như vậy một tham số nhỏ nghĩa là một phương pháp nhanh, và @sec:scbr-lower-bounds cho biết tham số có thể nhỏ đến đâu. Các hàm chắn của @sec:scbr-entropic tồn tại cho mỗi tập, nhưng gradient của chúng là các tích phân, và với hầu hết các tập không ai tính chúng chính xác được. Theo tiêu đề của nó, bài báo của Güler và Tunçel mô tả tham số của hàm chắn cho các nón thuần nhất; chúng tôi không mở bài báo đó [@gulertuncel1998].

## Sách khác

Chuyên khảo của Nesterov và Nemirovski trình bày các hàm chắn tự tương hợp và các phương pháp bám đường cho các quy hoạch lồi; chúng tôi không mở nó [@nesterov1994]. Chương 5 trong các bài giảng của Nesterov trình bày các hàm và hàm chắn tự tương hợp, với một phương pháp bám đường [@nesterov2018]. Cuốn sách của Renegar, *A Mathematical View of Interior-Point Methods in Convex Optimization*, trình bày các quy hoạch lồi tổng quát [@renegar2001]. Các ghi chú bài giảng của Nemirovski được cung cấp miễn phí. Chúng phát biểu hàm chắn phổ dụng và tham số $O(n)$ của nó mà không chứng minh [@nemirovski1996, Section 16.2.1].
