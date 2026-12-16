---
title: Tập sắp thứ tự, đại số liên thuộc và nghịch đảo Möbius
source: content/D2-combinatorics/09-mobius-inversion/index.md
source_hash: "6aefa090"
translator: agent
reviewed_by: ""
---

Các phân hoạch tập hợp của $\{1, 2, 3, 4\}$ tạo thành một tập sắp thứ tự, trong đó một phân hoạch nằm dưới một phân hoạch khác khi mỗi khối của nó nằm trong một khối của phân hoạch kia. @fig:mob-opening vẽ biểu đồ Hasse của tập sắp thứ tự này, và đặt một số lên mỗi phân hoạch. Số ở đáy là 1, và mỗi số khác bằng trừ tổng các số nằm dưới nó. Số ở đỉnh là $-6 = -3!$.

::: figure fig:mob-opening {fig=d2-mob-opening width=1.0}
15 phân hoạch tập hợp của $\{1, 2, 3, 4\}$, sắp theo quan hệ mịn hơn, với phân hoạch thành các tập một phần tử ở đáy. Đĩa tô màu dưới mỗi phân hoạch $\sigma$ chứa giá trị $\mu(\hat{0}, \sigma)$, và mỗi màu đĩa ứng với một giá trị. Mỗi giá trị bằng trừ tổng các giá trị nằm dưới nó. Giá trị ở đỉnh là $-6$.
:::

Các số này là các giá trị của hàm Möbius của tập sắp thứ tự. Mỗi tập sắp thứ tự hữu hạn đều có một hàm như vậy, và nó biến các tổng trên các phần tử nằm dưới một điểm thành các giá trị tại điểm đó, và ngược lại. Nguyên lý bao hàm và loại trừ của D1 là trường hợp các tập con của một tập hợp. Phép nghịch đảo các tổng theo ước của lý thuyết số là trường hợp các ước của một số, với hàm Möbius cổ điển $\mu(n)$. Phép nghịch đảo nhị thức của Chương 1 là trường hợp thứ ba.

Chương này dựng khung chung cho tất cả các trường hợp đó. Một hàm hai biến trên các đoạn của một tập sắp thứ tự là một ma trận tam giác trên, và tích chập của hai hàm như vậy là tích của các ma trận. Hàm zeta là ma trận toàn số một, và hàm Möbius là nghịch đảo của nó. Sau đó ta tính hàm Möbius của bốn dàn: các tập con, các ước, các không gian con của $\mathbb{F}_p^n$ và các phân hoạch tập hợp. Dàn cuối cùng đếm lại các đồ thị liên thông, và cho công thức mũ của Chương 8 từ một phía khác. Định lý P. Hall viết $\mu$ thành một tổng đan dấu đếm các xích. Chương kết thúc với các vòng cổ không tuần hoàn, các từ Lyndon và các đa thức bất khả quy trên $\mathbb{F}_p$, tất cả đều có cùng một số đếm.

## Mục tiêu

Học xong chương này, bạn có thể:

- làm việc với xích, phản xích, đoạn, hạng và tích của các tập sắp thứ tự, và với bốn dàn của chương;
- tính toán trong đại số liên thuộc của một tập sắp thứ tự, và đếm các phần tử và các xích của một đoạn bằng các lũy thừa của $\zeta$;
- tính một hàm Möbius bằng hệ thức truy hồi của nó, bằng định lý tích và bằng định lý Hall;
- nghịch đảo một tổng trên các phần tử nằm dưới hoặc nằm trên một điểm, và nhận được nguyên lý bao hàm và loại trừ và phép nghịch đảo các tổng theo ước như các trường hợp riêng;
- tính hàm Möbius của dàn không gian con và dàn phân hoạch bằng cách đếm các ánh xạ, và dùng chúng để đếm các đồ thị liên thông;
- đếm các từ Lyndon, các vòng cổ nguyên thủy và các đa thức bất khả quy trên $\mathbb{F}_p$.

## Kiến thức cần có

Từ F1 bạn cần [[partial-order|thứ tự bộ phận]], [[hasse-diagram|biểu đồ Hasse]] và [[least-upper-bound|cận trên nhỏ nhất]] (Chương 6), và [[euler-phi|hàm phi Euler]]. Từ D1 bạn cần [[inclusion-exclusion|nguyên lý bao hàm và loại trừ]] (Chương 5), [[partition|các phân hoạch tập hợp]] và [[stirling-first-kind|các số Stirling loại một]] (Chương 8). Từ A1 bạn cần [[subspace|không gian con]], [[basis|cơ sở]] và [[linear-map|ánh xạ tuyến tính]]. Từ cuốn sách này bạn cần các hệ số nhị thức Gauss và [[q-binomial-theorem|định lý q-nhị thức]] của Chương 4, các vòng cổ của Chương 7 và các đồ thị liên thông của Chương 8.
