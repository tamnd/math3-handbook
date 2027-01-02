---
title: "Bản đồ các mặt phẳng"
source: content/G25-incidence-geometry-and-buildings/06-non-desarguesian-planes/09-ndpl-classes.md
source_hash: "4700c3ee"
translator: agent
reviewed_by: ""
---

Bây giờ ta đã gặp các mặt phẳng với các mức đối xứng khác nhau: các mặt phẳng Pappus và các mặt phẳng Desargues, các mặt phẳng Moufang, các mặt phẳng tịnh tiến và các mặt phẳng đối ngẫu của chúng, và các mặt phẳng Hughes. Mục này đặt các mặt phẳng đó trên một bản đồ, trước hết theo các cặp $(C, l)$ mà với chúng một mặt phẳng là $(C, l)$-bắc cầu, và sau đó theo các mặt phẳng cấp $9$.

## Tính bắc cầu như một thước đo

Với một mặt phẳng xạ ảnh $\Pi$, đặt
$$ \mathcal{T}(\Pi) = \{ (C, l) : \Pi \text{ là } (C, l)\text{-bắc cầu} \} . $$
Theo bước chuyển trong chứng minh của @thm:ndpl-moufang, một đẳng cấu $g$ từ $\Pi$ lên một mặt phẳng $\Pi'$ biến $\mathcal{T}(\Pi)$ lên $\mathcal{T}(\Pi')$. Vậy hình dạng của $\mathcal{T}(\Pi)$ là một tính chất của mặt phẳng, không phải của các tọa độ của mặt phẳng. Các kết quả của chương này và của Chương 2 được phát biểu lại như sau.

- $\Pi$ là một mặt phẳng tịnh tiến đối với một đường thẳng $l$ khi và chỉ khi $\mathcal{T}(\Pi)$ chứa cặp $(C, l)$ với mỗi điểm $C$ của $l$ (@def:ndpl-translation-plane).
- $\Pi$ là một mặt phẳng Moufang khi và chỉ khi $\mathcal{T}(\Pi)$ chứa mỗi cặp $(C, l)$ trong đó điểm $C$ nằm trên đường thẳng $l$ (@def:ndpl-moufang).
- $\Pi$ là mặt phẳng Desargues khi và chỉ khi $\mathcal{T}(\Pi)$ chứa mọi cặp (@cor:dsrg-all).
- Với một mặt phẳng tịnh tiến $\Pi(Q)$, cặp $((\infty), [0, 0])$ nằm trong $\mathcal{T}(\Pi(Q))$ khi và chỉ khi $Q$ là một gần trường (@prop:ndpl-associative).

**Phân loại Lenz-Barlotti** sắp xếp các mặt phẳng xạ ảnh theo các tập $\mathcal{T}(\Pi)$ có thể có. Lenz đưa ra phân loại này năm 1954, và Barlotti làm mịn phân loại năm 1957. Ta lấy các sự kiện sau từ bài tổng quan trong bài báo của Coulter [@coulter2016, Section 5]. Các kiểu đi từ I và II, với ít hoặc không có tính bắc cầu nào, lên đến kiểu VII.2 của các mặt phẳng Desargues. Không mặt phẳng nào có kiểu VI. Một mặt phẳng tịnh tiến, và cũng vậy với mặt phẳng đối ngẫu của một mặt phẳng tịnh tiến, có kiểu IV hoặc cao hơn. Một mặt phẳng có một đường thẳng tịnh tiến và một điểm tịnh tiến trên đường thẳng này có kiểu V hoặc cao hơn. Người ta biết các mặt phẳng vô hạn có các kiểu III.1, III.2 và VII.1, nhưng không mặt phẳng hữu hạn nào có một trong các kiểu này. Với VII.1, lý do là định lý Artin-Zorn của Mục 6.8. Năm 2016, Coulter viết rằng người ta chưa biết có tồn tại các mặt phẳng hữu hạn có các kiểu I.2, I.3, I.4 và II.2 hay không.

Ở đáy của thang là các mặt phẳng Hughes. Đó là lớp vô hạn đầu tiên gồm các mặt phẳng không có tính $(C, l)$-bắc cầu nào, và năm 2025, các mặt phẳng Hughes và các mặt phẳng Figueroa năm 1982 là các lớp vô hạn duy nhất được biết thuộc loại này [@brittaincoulterhui2025, Section 2]. @fig:ndpl-map cho thấy các lớp của chương này chứa nhau như thế nào.

::: figure fig:ndpl-map {fig=g25-ndpl-map width=0.8}
Các lớp mặt phẳng xạ ảnh trong chương này. Các mặt phẳng Pappus nằm trong các mặt phẳng Desargues, và các mặt phẳng Desargues nằm trong các mặt phẳng Moufang. Các mặt phẳng Moufang là mặt phẳng tịnh tiến với mỗi đường thẳng và là mặt phẳng tịnh tiến đối ngẫu với mỗi điểm. Với các mặt phẳng hữu hạn, ba lớp bên trong là một lớp. Các mặt phẳng Hughes nằm ngoài cả hai lớp tịnh tiến.
:::

## Bốn mặt phẳng cấp chín

Sai khác một đẳng cấu, có đúng bốn mặt phẳng xạ ảnh cấp $9$ [@moorhouse2007, Section 6 and Example 7.4]. Về điều này, Moorhouse dẫn một cuộc tìm kiếm bằng máy tính của Lam, Kolesova và Thiel năm 1991. Bốn mặt phẳng là các mặt phẳng sau.

1. $\mathbf{P}^2(\mathbb{F}_9)$, là một mặt phẳng Pappus.
2. Mặt phẳng Hall cấp $9$. Theo @ex:ndpl-hall-nine, đây là mặt phẳng của gần trường của Mục 6.1. Mặt phẳng này là một mặt phẳng tịnh tiến đối với $l_\infty$.
3. Mặt phẳng đối ngẫu của mặt phẳng Hall. Mặt phẳng này có một điểm tịnh tiến.
4. Mặt phẳng Hughes cấp $9$ của Mục 6.6.

Mặt phẳng cổ điển và mặt phẳng Hughes đẳng cấu với các mặt phẳng đối ngẫu của chúng, còn mặt phẳng Hall thì không [@moorhouse2007, Section 6]. Các nhóm cộng tuyến đầy đủ của bốn mặt phẳng có $1$, $2$, $2$ và $2$ quỹ đạo trên các đường thẳng. Bỏ đi một đường thẳng của mỗi quỹ đạo cho đúng $1 + 2 + 2 + 2 = 7$ mặt phẳng afin cấp $9$, sai khác một đẳng cấu [@moorhouse2007, Example 7.4]. Chương trình của chương này thêm một phép đếm phân biệt ngay ba trong các mặt phẳng. Mặt phẳng $\mathbf{P}^2(\mathbb{F}_9)$ không có mặt phẳng con cấp $2$, mặt phẳng Hall và mặt phẳng đối ngẫu của nó mỗi mặt phẳng có $51840$ mặt phẳng con như vậy, và mặt phẳng Hughes có $33696$ mặt phẳng con như vậy (@exr:ndpl-fano-count).

## Các cấp lớn hơn

Các bài giảng của Moorhouse liệt kê các mặt phẳng đã biết của một số cấp nhỏ [@moorhouse2007, Table 6.6]. Ta đọc bản tháng 8 năm 2017. Sai khác một đẳng cấu, có ít nhất $22$ mặt phẳng cấp $16$, ít nhất $193$ mặt phẳng cấp $25$ và ít nhất $13$ mặt phẳng cấp $27$. Sai khác một đẳng cấu và phép đối ngẫu, đây là ít nhất $13$, $99$ và $8$ mặt phẳng. Với mỗi cấp nguyên tố đến $31$, bảng chỉ liệt kê $\mathbf{P}^2(\mathbb{F}_p)$. Trong các bài giảng, Moorhouse gọi câu hỏi có tồn tại một mặt phẳng hữu hạn có cấp không phải là lũy thừa của số nguyên tố hay không là bài toán còn mở quan trọng nhất của hình học hữu hạn. Ông gọi câu hỏi mỗi mặt phẳng cấp nguyên tố có phải là mặt phẳng Desargues hay không có lẽ là bài toán quan trọng thứ hai [@moorhouse2007, Section 6]. Ngày 1 tháng 1 năm 2027, ngày ta tìm kiếm, ta không tìm thấy báo cáo nào giải quyết một trong hai câu hỏi này.

::: check chk:ndpl-classes
1. Cho $\Pi$ là mặt phẳng Hall cấp $9$. Bạn biết những cặp $(C, l)$ nào với $C$ trên $l$ nằm trong $\mathcal{T}(\Pi)$? Cặp $((\infty), [0, 0])$ có nằm trong đó không?
2. Vì sao một mặt phẳng Moufang hữu hạn không thể có kiểu VII.1?
3. Một mặt phẳng cấp $9$ có một mặt phẳng con cấp $2$. Mặt phẳng đó có thể là mặt phẳng nào trong bốn mặt phẳng?
:::
