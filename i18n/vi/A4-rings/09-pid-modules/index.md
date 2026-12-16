---
title: Môđun trên miền iđêan chính và dạng chuẩn Smith
source: content/A4-rings/09-pid-modules/index.md
source_hash: "4a2d590f"
translator: agent
reviewed_by: ""
---

Các tập trước đã hai lần rút gọn ma trận về dạng đường chéo. A2, Chương 7 rút gọn một ma trận trên $F[x]$, ma trận $xI - A$ của một toán tử, và đọc ra dạng chính tắc hữu tỉ. A3, Chương 8 rút gọn một ma trận nguyên, các quan hệ của một nhóm abel, và đọc ra cấu trúc của nhóm. Hai chứng minh gần như giống nhau từng chữ. Cả hai đều chia có dư, và cả hai đều kết thúc với một ma trận đường chéo mà các phần tử chia hết cho nhau. @fig:snf-opening cho thấy một phép rút gọn như vậy với một ma trận nguyên.

::: figure fig:snf-opening {fig=a4-snf-opening width=0.95}
Một ma trận nguyên trên đường đi tới dạng chuẩn Smith của nó. Mỗi khung có được từ khung trước nó bằng các phép biến đổi hàng và cột với hệ số nguyên. Khung đầu tiên là ma trận $A$, khung thứ hai đã làm sạch hàng và cột đầu tiên, khung thứ ba đã làm sạch hàng và cột thứ hai, và khung cuối cùng là $\operatorname{diag}(1, 2, 12)$, với $1 \mid 2 \mid 12$.
:::

Chương này chứng minh định lý chung một lần, cho mọi miền iđêan chính $R$. Chương 8 đã cho ngôn ngữ. Một môđun hữu hạn sinh $M$ trên $R$ là một thương $R^n / K$, và $K$ được sinh ra bởi các cột của một ma trận biểu diễn. Các phép biến đổi hàng và cột thay đổi ma trận nhưng giữ nguyên môđun. Trên một miền iđêan chính, chúng đưa ma trận về dạng $\operatorname{diag}(d_1, \dots, d_r, 0, \dots, 0)$ với $d_1 \mid d_2 \mid \dots \mid d_r$. Khi đó
$$ M \cong R/(d_1) \oplus \dots \oplus R/(d_r) \oplus R^{n - r} , $$
và các phần tử $d_i$ không khả nghịch, cùng với số $n - r$, được xác định bởi $M$. Đây là định lý cấu trúc của các môđun hữu hạn sinh trên một miền iđêan chính. Với $R = \mathbb{Z}$, nó là định lý cấu trúc của các nhóm abel trong A3. Với $R = F[x]$ và môđun $V_T$ của một toán tử, nó cho dạng hữu tỉ và dạng Jordan của A2, như Chương 10 chỉ ra.

Chương này trước hết chứng minh rằng một môđun con của $R^n$ là tự do. Sau đó nó chứng minh dạng chuẩn Smith với một bước mới, bước Bézout, dùng được ở những chỗ phép chia có dư không dùng được. Nó tìm các cơ sở của $R^n$ và của một môđun con khớp với nhau, và chứng minh định lý cấu trúc dưới hai dạng cùng tính duy nhất của nó. Chương kết thúc với các hệ quả cho xoắn, cho môđun cyclic và cho nhóm abel. Một gói Go tính dạng chuẩn Smith trên $\mathbb{Z}$ và trên $\mathbb{Q}[x]$, cùng các ma trận đổi cơ sở $P$ và $Q$.

## Mục tiêu

Học xong chương này, bạn có thể:

- giải thích vì sao các dạng Smith của A2 và A3 là hai trường hợp của một định lý;
- chứng minh rằng một môđun con của $R^n$ trên một miền iđêan chính là tự do với hạng không quá $n$;
- rút gọn một ma trận trên một miền iđêan chính về dạng chuẩn Smith, với các bước Bézout ở những chỗ phép chia có dư không dùng được;
- tính dạng chuẩn Smith từ các ước chung lớn nhất của các định thức con, và dùng nó để kiểm tra một phép rút gọn;
- tìm các cơ sở xếp chồng cho một môđun con của $R^n$;
- viết một môđun hữu hạn sinh trên một miền iđêan chính dưới dạng nhân tử bất biến và dưới dạng ước sơ cấp, và chuyển qua lại giữa hai dạng;
- chứng minh rằng hạng, các nhân tử bất biến và các ước sơ cấp được xác định bởi môđun;
- quyết định một môđun hữu hạn sinh có tự do, xoắn hay cyclic hay không;
- liệt kê các nhóm abel có một cấp cho trước, và đếm các nhóm con có chỉ số hữu hạn trong $\mathbb{Z}^2$.

## Kiến thức cần có

Từ Chương 4 bạn cần [[principal-ideal-domain|miền iđêan chính]], [[euclidean-domain|miền Euclid]], ước chung lớn nhất và đẳng thức Bézout trong một miền iđêan chính (@prop:ufd-pid-bezout), và phân tích duy nhất (@thm:ufd-pid-ufd). Từ Chương 7 bạn cần [[ring-chinese-remainder|định lý phần dư Trung Hoa cho vành]] (@thm:rcrt-crt). Từ Chương 8 bạn cần [[module|môđun]], [[quotient-module|môđun thương]], [[module-direct-sum|tổng trực tiếp của các môđun]], [[free-module|môđun tự do]] và [[module-rank|hạng của môđun tự do]], [[torsion-element|phần tử xoắn của môđun]] và môđun con xoắn, và [[module-presentation|ma trận biểu diễn]]. Từ A2, Chương 7 bạn cần [[smith-form|dạng Smith]] trên $F[x]$, và từ A3, Chương 8 bạn cần [[integer-smith-form|dạng Smith]] trên các số nguyên và [[abelian-invariant-factors|các nhân tử bất biến]] của một nhóm abel.
