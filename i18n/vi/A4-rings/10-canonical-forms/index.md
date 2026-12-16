---
title: Tìm lại các dạng chính tắc của A2
source: content/A4-rings/10-canonical-forms/index.md
source_hash: "a48d71d3"
translator: agent
reviewed_by: ""
---

A2, Chương 6 và 7 đã phân loại các ma trận vuông trên một trường, sai khác đồng dạng. Tập đó dựng dạng Jordan từ các không gian riêng suy rộng và các xích, và dựng dạng chính tắc hữu tỉ từ các không gian con cyclic và dạng Smith của $xI - A$. Mỗi chứng minh được làm cho riêng mục đích của nó. Chương 9 của tập này đã chứng minh một định lý cho mọi môđun hữu hạn sinh trên một miền iđêan chính. Chương này áp dụng định lý đó cho vành $F[x]$ và môđun $V_A$ của một ma trận, và thu được cả hai dạng của A2 như các hệ quả.

@fig:canf-opening cho thấy toàn bộ con đường với một ma trận. Ma trận $A$ biểu diễn môđun $V_A$ thông qua $xI - A$. Dạng chuẩn Smith của $xI - A$ cho các nhân tử bất biến, và chúng cho dạng chính tắc hữu tỉ. Các nhân tử lũy thừa nguyên tố của chúng, tức các ước sơ cấp, cho dạng Jordan khi các giá trị riêng nằm trong $F$.

::: figure fig:canf-opening {fig=a4-canf-opening width=1.0}
Một ma trận và ba dạng của nó. Bên trái: một ma trận nguyên $A$ cỡ $3 \times 3$. Thứ hai: dạng chuẩn Smith của $xI - A$ trên $\mathbb{Q}[x]$, với một nhân tử bất biến $(x - 1)^2(x - 2)$. Thứ ba: dạng chính tắc hữu tỉ, ma trận đồng hành của nhân tử đó. Bên phải: dạng Jordan, với các khối $J_2(1)$ và $J_1(2)$ được tô đậm.
:::

Chương này trước hết đọc $V_T$ như một môđun xoắn hữu hạn sinh trên $F[x]$, và chứng minh rằng $xI - A$ biểu diễn nó. Định lý cấu trúc khi đó cho dạng chính tắc hữu tỉ, phép kiểm tra đồng dạng và dạng Jordan. Hạng của các lũy thừa của $A - \lambda I$ đếm các khối Jordan, theo lập luận đếm của định lý duy nhất. Định lý Cayley-Hamilton và phép kiểm tra một ma trận chéo hóa được suy ra từ các nhân tử bất biến. Một từ điển đối chiếu các nhóm abel của A3 với các toán tử của A2. Chương kết thúc với các lớp đồng dạng của các ma trận cỡ $2 \times 2$ trên một trường hữu hạn. Một gói Go tính dạng hữu tỉ và dạng Jordan của một ma trận hữu tỉ bằng dạng chuẩn Smith của Chương 9.

## Mục tiêu

Học xong chương này, bạn có thể:

- đọc một toán tử $T$ trên một không gian vectơ như một môđun xoắn hữu hạn sinh $V_T$ trên $F[x]$, và các không gian con bất biến của nó như các môđun con;
- chứng minh rằng $xI - A$ là một ma trận biểu diễn của $V_A$ trên mọi trường;
- thu được dạng chính tắc hữu tỉ của một ma trận từ dạng chuẩn Smith của $xI - A$, và chứng minh sự tồn tại và tính duy nhất của nó từ định lý cấu trúc;
- quyết định hai ma trận có đồng dạng không, và chỉ ra rằng tính đồng dạng không phụ thuộc vào trường;
- thu được dạng Jordan từ các ước sơ cấp, và đếm các khối Jordan từ hạng của các lũy thừa của $A - \lambda I$;
- chứng minh lại định lý Cayley-Hamilton, tìm đa thức tối tiểu từ các nhân tử bất biến, và quyết định một ma trận có chéo hóa được không;
- chuyển một phát biểu về các nhóm abel hữu hạn thành một phát biểu về toán tử, và ngược lại;
- đếm các lớp đồng dạng của các ma trận cỡ $2 \times 2$ trên một trường hữu hạn, và các lớp liên hợp của $\mathrm{GL}_2$ trên trường đó.

## Kiến thức cần có

Từ Chương 4, bạn cần biết $F[x]$ là một [[euclidean-domain|miền Euclid]], nên là một [[principal-ideal-domain|miền iđêan chính]], và một đa thức bất khả quy sinh ra một [[maximal-ideal|iđêan tối đại]]. Từ Chương 8, bạn cần [[module|môđun]], [[submodule|môđun con]], [[cyclic-module|môđun cyclic]], [[module-direct-sum|tổng trực tiếp của các môđun]], [[module-presentation|ma trận biểu diễn]] và linh hóa tử. Từ Chương 9, bạn cần [[smith-normal-form|dạng chuẩn Smith trên miền iđêan chính]], [[structure-theorem-pid|định lý cấu trúc của môđun hữu hạn sinh]], [[module-invariant-factors|các nhân tử bất biến của môđun]] và [[module-elementary-divisors|các ước sơ cấp của môđun]], cùng chứng minh của @thm:snf-uniqueness. Từ A2, bạn cần [[module-of-operator|môđun của toán tử]], [[cyclic-subspace|không gian con xyclic]], [[companion-matrix|ma trận đồng hành]], [[minimal-polynomial|đa thức tối tiểu]], [[jordan-block|khối Jordan]], [[jordan-form|dạng Jordan]] và [[rational-canonical-form|dạng chính tắc hữu tỉ]]. Từ A3, bạn cần [[conjugacy-class|lớp liên hợp]], [[centralizer|tâm hóa tử]] và [[general-linear-group|nhóm tuyến tính tổng quát]].
