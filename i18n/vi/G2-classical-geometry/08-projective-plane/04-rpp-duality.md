---
title: Đối ngẫu
source: content/G2-classical-geometry/08-projective-plane/04-rpp-duality.md
source_hash: "24af82ca"
translator: agent
reviewed_by: ""
---

Các tiên đề P1 và P2 chỉ khác nhau ở hai từ “điểm” và “đường thẳng”. Tính đối xứng này biến mỗi định lý về mặt phẳng xạ ảnh thành một định lý thứ hai.

::: definition def:rpp-dual-plane (Mặt phẳng đối ngẫu)
Đối ngẫu của một mặt phẳng xạ ảnh $\Pi$ là cấu trúc $\Pi^*$ có các điểm là các đường thẳng của $\Pi$ và có các đường thẳng là các điểm của $\Pi$. Một điểm $\ell$ của $\Pi^*$ nằm trên một đường thẳng $P$ của $\Pi^*$ khi điểm $P$ nằm trên đường thẳng $\ell$ trong $\Pi$.
:::

::: theorem thm:rpp-duality (Nguyên lý đối ngẫu)
Đối ngẫu của một mặt phẳng xạ ảnh là một mặt phẳng xạ ảnh. Vậy nếu một mệnh đề về điểm, đường thẳng và quan hệ liên thuộc suy ra được từ P1, P2 và P3, thì mệnh đề đối ngẫu của nó cũng suy ra được từ chúng. Mệnh đề đối ngẫu đổi chỗ các từ điểm và đường thẳng, “nằm trên” và “đi qua”, “thẳng hàng” và “đồng quy”.
:::

::: proof
Trong $\Pi^*$, tiên đề P1 nói rằng hai đường thẳng phân biệt của $\Pi$ gặp nhau tại đúng một điểm, tức là P2 cho $\Pi$. Tương tự, P2 cho $\Pi^*$ là P1 cho $\Pi$. Với P3, ta cần bốn đường thẳng của $\Pi$, không có ba đường nào đi qua một điểm. Cho $A$, $B$, $C$, $D$ là bốn điểm của P3 cho $\Pi$, và lấy các đường thẳng $AB$, $BC$, $CD$, $DA$. Ba đường bất kỳ trong số đó có hai đường gặp nhau tại một trong bốn điểm, và đường thứ ba không đi qua điểm đó. Chẳng hạn $AB$ và $BC$ gặp nhau tại $B$, và $B$ không nằm trên $CD$ hay trên $DA$, vì không có ba điểm nào trong bốn điểm thẳng hàng.

Bây giờ cho $S$ là một mệnh đề được chứng minh từ các tiên đề. Chứng minh của nó đúng trong mọi mặt phẳng xạ ảnh, nói riêng trong $\Pi^*$. Đọc trong $\Pi^*$ bằng các từ của $\Pi$, mệnh đề $S$ cho $\Pi^*$ là mệnh đề đối ngẫu cho $\Pi$.
:::

Đây là **đối ngẫu xạ ảnh**. Chứng minh một định lý là chứng minh luôn định lý đối ngẫu của nó, không tốn thêm gì. Trong mặt phẳng afin không có nguyên lý như vậy, vì hai điểm luôn có một đường thẳng, còn hai đường thẳng có thể không có điểm chung.

::: example ex:rpp-dual-statements (Các mệnh đề đối ngẫu)
1. Đối ngẫu của P3 là: có bốn đường thẳng, không có ba đường nào đi qua một điểm.
2. Trong @thm:rpp-counts, phần 1 là đối ngẫu của mệnh đề mỗi đường thẳng có $n + 1$ điểm. Phần 3 là đối ngẫu của phần 2.
3. Một tứ đỉnh toàn phần là bốn điểm, không có ba điểm nào thẳng hàng, cùng với sáu đường thẳng nối chúng theo từng cặp. Đối ngẫu của nó là một tứ cạnh toàn phần: bốn đường thẳng, không có ba đường nào đồng quy, cùng với sáu điểm nơi chúng gặp nhau theo từng cặp.
4. Đối ngẫu của “các điểm $P$, $Q$, $R$ nằm trên một đường thẳng” là “các đường thẳng $p$, $q$, $r$ đi qua một điểm”.
:::

## Đối ngẫu của $\mathbf{P}^2(F)$

Với mặt phẳng trên một trường, đối ngẫu lại chính là mặt phẳng đó. Điểm $[x : y : z]$ nằm trên đường thẳng $[a : b : c]$ khi $ax + by + cz = 0$. Điều kiện này không đổi khi hai bộ ba đổi vai trò. Vậy ánh xạ gửi điểm $[a : b : c]$ tới đường thẳng $[a : b : c]$, và đường thẳng $[a : b : c]$ tới điểm $[a : b : c]$, là một đẳng cấu từ $\mathbf{P}^2(F)^*$ lên $\mathbf{P}^2(F)$. Trong ngôn ngữ đại số tuyến tính, một đường thẳng là một không gian con $W$ có số chiều $2$ của $F^3$. Nó là hạt nhân của một phần tử khác không của [[dual-space|không gian đối ngẫu]] của $F^3$, duy nhất sai khác một vô hướng. Vậy các đường thẳng của $\mathbf{P}^2(F)$ là các điểm của không gian xạ ảnh của không gian đối ngẫu. @thm:rpp-join-meet đã cho thấy tính đối xứng này: cùng một tích có hướng tìm ra cả đường nối và giao điểm.

Vậy trong $\mathbf{P}^2(F)$, đối ngẫu của mỗi mệnh đề đúng về điểm và đường thẳng đều đúng, kể cả khi mệnh đề dùng nhiều hơn các tiên đề. @cor:rpp-dual-desargues là một ứng dụng đầu tiên.

::: example ex:rpp-dual-fano (Đối ngẫu của mặt phẳng Fano)
Trong $\mathbf{P}^2(\mathbb{F}_2)$, đường thẳng $[a : b : c]$ là tập các $x$ với $a \cdot x = 0$. Đường thẳng $[1 : 1 : 1]$ chứa $110$, $101$ và $011$, là đường tròn của @fig:rpp-fano. Theo đối ngẫu, điểm $111$ nằm trên ba đường thẳng $[1 : 1 : 0]$, $[1 : 0 : 1]$ và $[0 : 1 : 1]$, là ba đường trung tuyến.
:::

::: check chk:rpp-duality
1. Phát biểu đối ngẫu của: “hai điểm phân biệt bất kỳ nằm trên đúng một đường thẳng”.
2. Một tứ cạnh toàn phần có $4$ đường thẳng và $6$ điểm, với $3$ điểm trên mỗi đường thẳng. Đối ngẫu của nó có bao nhiêu điểm và bao nhiêu đường thẳng, và có bao nhiêu đường thẳng đi qua mỗi điểm của nó?
3. Ba điểm nào nằm trên đường thẳng $[1 : 0 : 1]$ của $\mathbf{P}^2(\mathbb{F}_2)$?
:::
