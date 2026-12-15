---
title: Đường đi trên lưới không giao nhau và bổ đề Lindström-Gessel-Viennot
source: content/D2-combinatorics/02-lgv/index.md
source_hash: "146cf8fa"
translator: agent
reviewed_by: ""
---

@fig:lgv-opening cho thấy ba đường đi trên lưới, từ $A_1, A_2, A_3$ tới $B_1, B_2, B_3$, không chạm nhau. Có bao nhiêu họ như vậy? Với một đường đi, câu trả lời là một hệ số nhị thức. Với ba đường đi, đó là một định thức $3 \times 3$ của các hệ số nhị thức, ở đây là 4116. Chương này chứng minh rằng các định thức đếm các họ đường đi không gặp nhau, rồi dùng điều này để đếm các phân hoạch phẳng, các cách lát một lục giác và các bảng Young.

::: figure fig:lgv-opening {fig=d2-lgv-opening width=1.0}
Ba đường đi trên lưới không gặp nhau, được tô màu, từ các nguồn $A_r = (r, -r)$ tới các đích $B_r = (r + 4, 3 - r)$. Có 4116 họ như vậy, bằng định thức của ma trận $\bigl(\binom{7}{4 - i + j}\bigr)_{i,j=1}^{3}$.
:::

Định thức của một ma trận là một tổng có dấu trên các hoán vị. Nếu các phần tử của ma trận đếm các đường đi, mỗi số hạng đếm các họ đường đi, kèm theo một dấu. Một phép đối hợp đổi dấu từ Chương 1 tráo đổi phần đuôi của hai đường đi tại một điểm gặp nhau và triệt tiêu mọi họ có hai đường đi gặp nhau. Đây là bổ đề của Lindström, Gessel và Viennot. Khi các nguồn và các đích nằm đúng thứ tự trên mặt phẳng, chỉ hoán vị đồng nhất còn lại, và định thức là một số đếm. Các ứng dụng là công thức của MacMahon cho các phân hoạch phẳng trong một hộp, các định thức Hankel của các số Catalan, và phép đếm các bảng Young nửa chuẩn.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính ma trận đường đi của một đồ thị không có chu trình có trọng số và định thức của nó bằng phép khử không phân số;
- phát biểu và chứng minh bổ đề Lindström-Gessel-Viennot bằng phép tráo đuôi;
- kiểm tra rằng các nguồn và các đích của các đường đi trên lưới buộc hoán vị phải là hoán vị đồng nhất, và đếm các cặp đường đi bằng một định thức $2 \times 2$;
- chuyển qua lại giữa các phân hoạch phẳng trong một hộp, các cách lát hình thoi một lục giác và các họ đường đi, và phát biểu công thức của MacMahon;
- tính các định thức Hankel của các số Catalan và các số Motzkin bằng các họ đường đi;
- đếm các bảng Young nửa chuẩn của một hình dạng bằng một định thức của các hệ số nhị thức.

## Kiến thức cần có

Từ D1 bạn cần [[lattice-path|đường đi trên lưới]] và cách đếm chúng bằng hệ số nhị thức (Chương 3), cùng [[integer-partition|phân hoạch]] và [[catalan-number|số Catalan]] (Chương 7). Từ A1 bạn cần [[determinant|định thức]] như một tổng có dấu trên các hoán vị (Chương 7). Từ Chương 1 bạn cần [[sign-reversing-involution|phép đối hợp đổi dấu]] và [[dyck-path|đường Dyck]].
