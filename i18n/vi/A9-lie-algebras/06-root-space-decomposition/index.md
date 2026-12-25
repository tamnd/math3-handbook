---
title: "Đại số con Cartan và phân tích không gian nghiệm"
source: content/A9-lie-algebras/06-root-space-decomposition/index.md
source_hash: "ef06d4ae"
translator: agent
reviewed_by: ""
---

Trong $\mathfrak{sl}_3$, móc với một ma trận đường chéo nhân mỗi đơn vị ma trận $E_{ij}$ với một số. Với $i \neq j$ các số này là sáu hàm tuyến tính của ma trận đường chéo. Khi vẽ chúng như các vectơ, ta được các đỉnh của một lục giác đều (@fig:rtsp-opening).

::: figure fig:rtsp-opening {fig=a9-rtsp-opening width=0.75}
Sáu hàm $\varepsilon_i - \varepsilon_j$ của $\mathfrak{sl}_3$ được vẽ như các vectơ trong mặt phẳng. Mỗi đỉnh mang đơn vị ma trận $E_{ij}$ mà trên đó $\operatorname{diag}(h_1, h_2, h_3)$ tác động bằng $h_i - h_j$. Điểm $0$ ở tâm đại diện cho các ma trận đường chéo.
:::

Chương này tìm một hình như vậy trong mọi đại số Lie nửa đơn $L$ trên $\mathbb{C}$. Một đại số con $H$ thay cho các ma trận đường chéo, và một tập hữu hạn các hàm tuyến tính trên $H$, gọi là các nghiệm, thay cho sáu đỉnh. Mỗi nghiệm đi cùng một bản sao riêng của $\mathfrak{sl}_2$ bên trong $L$. Ta đã biết các môđun của những bản sao này từ Chương 2, và chúng cho các điều kiện mạnh lên các nghiệm. Ở cuối chương, các nghiệm là các vectơ trong một không gian thực có tích trong, và ta tính chúng cho các đại số cổ điển.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một đại số con có là đại số con xuyến hay không, và tách một môđun thành các không gian trọng của nó;
- chứng minh rằng một đại số con xuyến tối đại là tâm hóa tử của chính nó, và quyết định một đại số con có là đại số con Cartan hay không;
- tính các nghiệm, các không gian nghiệm và các đối nghiệm của một đại số Lie gồm các ma trận;
- tìm bản sao của $\mathfrak{sl}_2$ thuộc về một nghiệm, và dùng nó để chứng minh rằng các không gian nghiệm có số chiều $1$;
- tính các dây nghiệm, và đọc số nguyên $\beta(h_\alpha)$ từ một dây;
- chứng minh rằng dạng Killing cho một tích trong trên không gian sinh thực của các nghiệm;
- viết ra các nghiệm của $\mathfrak{sl}_n$, $\mathfrak{so}_n$ và $\mathfrak{sp}_{2n}$, và đếm chúng.

## Kiến thức cần có

Từ Chương 1 bạn cần [[lie-module|môđun Lie]], các đại số cổ điển và dạng khối của chúng (@ex:lalg-block-shapes). Từ Chương 2 bạn cần các môđun bất khả quy $V(m)$ của $\mathfrak{sl}_2$ (@thm:sltw-classification) và tính hoàn toàn khả quy cho $\mathfrak{sl}_2$. Từ Chương 3 bạn cần [[nilpotent-lie-algebra|đại số Lie lũy linh]], định lý Engel và dạng tam giác của một đại số giải được. Từ Chương 4 bạn cần [[killing-form|dạng Killing]]: nó bất biến, nó không suy biến trên một đại số nửa đơn, và ta biết nó cho các đại số cổ điển. Từ Chương 5 bạn cần [[abstract-jordan-decomposition|phân tích Jordan trừu tượng]]. Từ A2 bạn cần không gian đối ngẫu (Chương 3), các toán tử chéo hóa được giao hoán với nhau (Chương 4) và dạng song tuyến tính (Chương 10). Từ A1 bạn cần ma trận xác định dương (Chương 12).

## Quy ước

Trường là $\mathbb{C}$, và mọi đại số Lie và môđun đều hữu hạn chiều. Trừ khi ta nói khác, $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$, và $\kappa$ là dạng Killing của nó. Trong cuốn sách này đại số $0$ không nửa đơn. Nó sẽ có $H = 0$ và không có nghiệm nào, và sẽ không có gì để chứng minh.

Trong Chương 2 chữ $h$ là một phần tử của $\mathfrak{sl}_2$. Ở đây $H$ là một đại số con của $L$, và $h$ là một phần tử bất kỳ của $H$. Phần tử của $\mathfrak{sl}_2$ trở lại dưới tên $h_\alpha$, với một nghiệm $\alpha$ làm chỉ số. Ta viết $H^*$ cho không gian đối ngẫu của $H$ (@def:dual-space). Các phần tử của nó là các hàm tuyến tính $H \to \mathbb{C}$. Trên các ma trận đường chéo, $\varepsilon_i$ là hàm cho phần tử trên đường chéo ở vị trí $i$.
