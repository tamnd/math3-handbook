---
title: "Số nguyên tố trong cấp số cộng"
source: content/T3-analytic-number-theory/05-primes-in-progressions/index.md
source_hash: "34214b54"
translator: agent
reviewed_by: ""
---

Ta viết các số trên một đường xoắn ốc có tám tia, sao cho mỗi vòng có tám số. Khi đó mỗi tia là một lớp modulo 8. Trong @fig:anpr-opening, các số nguyên tố nhỏ hơn 400 được đánh dấu. Sau số nguyên tố 2, tất cả đều nằm trên bốn tia lẻ.

::: figure fig:anpr-opening {fig=t3-anpr-opening width=0.7}
Các số nguyên tố nhỏ hơn 400 trên một đường xoắn ốc có tám tia, mỗi tia ứng với một lớp modulo 8. Các dấu chỉ các lớp 1, 3, 5 và 7: hình tròn, hình vuông, hình thoi và hình tam giác. Số nguyên tố 2 là số nguyên tố duy nhất nằm trên một tia chẵn.
:::

Các lớp 1, 3, 5 và 7 có 15, 20, 22 và 20 số nguyên tố nhỏ hơn 400. Tới $10^6$, chúng có 19 552, 19 653, 19 623 và 19 669 số nguyên tố. Bốn danh sách này có kéo dài mãi không, và độ dài của chúng có luôn gần bằng nhau không?

Năm 1837, Dirichlet chứng minh rằng không danh sách nào như vậy kết thúc. Chứng minh của ông đưa câu hỏi về một điểm duy nhất: mỗi đặc trưng $\chi \ne \chi_0$ của Chương 4 có một hàm $L(s, \chi)$, và ta phải chứng tỏ rằng $L(1, \chi) \ne 0$. Với các đặc trưng thực, việc này cần một ý tưởng mới, và ta chứng minh một cận dưới tường minh của $L(1, \chi)$.

Sau đó ta đếm. Trong giới hạn, các lớp nguyên tố cùng nhau với $q$ có cùng một tỉ lệ các số nguyên tố. Nhưng những hiệu nhỏ giữa chúng không ngẫu nhiên: trong các bảng của chúng tôi, trong phần lớn thời gian, những lớp dẫn trước là những lớp không chứa số chính phương.

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao mọi thứ phụ thuộc vào các số $L(1, \chi)$;
- chứng minh rằng $L(1, \chi) \ne 0$ với các đặc trưng phức và với các đặc trưng thực;
- chứng minh định lý Dirichlet bằng tổng của $\frac{\log p}{p}$ trên một lớp;
- suy ra định lý số nguyên tố cho một lớp;
- giải thích vì sao bình phương của các số nguyên tố làm cho một số lớp bị tụt lại;
- tìm các số nguyên tố có các ký hiệu Legendre cho trước;
- đếm các số nguyên tố theo từng lớp bằng một cái sàng.

## Kiến thức cần có

Từ Chương 4 bạn cần tính trực giao của các đặc trưng (@thm:anch-orthogonality), bất đẳng thức Pólya-Vinogradov (@thm:anch-polya-vinogradov) và các tính chất đầu tiên của $L(s, \chi)$ (@prop:anch-l-basic, @prop:anch-continuation). Chương 1 cung cấp phép lấy tổng từng phần, bổ đề Landau (@thm:ands-landau) và các định lý Mertens (@thm:ands-mertens). Mục 5.6 dùng định lý Tauber của Chương 3 (@thm:anpt-tauberian). Chữ $p$ luôn chỉ một số nguyên tố, và $q \ge 1$ là môđun.
