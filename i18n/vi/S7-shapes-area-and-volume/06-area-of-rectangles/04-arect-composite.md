---
title: Các hình ghép từ hình chữ nhật
source: content/S7-shapes-area-and-volume/06-area-of-rectangles/04-arect-composite.md
source_hash: "e6311766"
translator: agent
reviewed_by: ""
---

Nhiều sàn nhà, khu vườn và bức tường không phải là hình chữ nhật. Nhưng ta thường cắt được chúng thành các hình chữ nhật. Trong mục này, bạn tìm diện tích của chúng theo hai cách: cộng các phần và bớt đi một phần.

## Cộng các phần

Một **hình ghép** là một hình được ghép từ những hình đơn giản hơn, như các hình chữ nhật. Hình chữ L ở @fig:arect-composite là một hình ghép. Mọi góc của nó đều là góc vuông. Ở S3, bạn đã cắt một hình chữ L thành hai hình chữ nhật và cộng diện tích của chúng. Ở đây ta làm việc đó bằng các độ dài, chứ không bằng các ô vuông đếm được.

::: figure fig:arect-composite {fig=s7-arect-composite width=0.95}
Ba cách tìm diện tích của cùng một hình chữ L. (a) Cắt ngang. (b) Cắt dọc. (c) Bớt góc nét đứt ra khỏi hình chữ nhật lớn.
:::

Ở (a), một nhát cắt ngang tạo ra một hình chữ nhật 9 m nhân 3 m ở dưới và một hình chữ nhật 4 m nhân 4 m ở trên. Cạnh 4 m ở bên hông phần trên từ đâu ra? Hình chữ L cao 7 m, và phần dưới cao 3 m, nên phần trên cao $7 - 3 = 4$ m. Diện tích là $9 \times 3 + 4 \times 4 = 27 + 16 = 43\ \text{m}^2$.

Ở (b), một nhát cắt dọc tạo ra một hình chữ nhật 4 m nhân 7 m và một hình chữ nhật 5 m nhân 3 m. Cạnh 5 m đến từ $9 - 4$. Diện tích là $28 + 15 = 43\ \text{m}^2$. Hai cách cắt cho cùng một diện tích, và phải như vậy: hình vẫn là hình đó.

## Bớt đi một phần

Ở (c), ta không cắt hình chữ L. Ta xem nó là một hình chữ nhật lớn, 9 m nhân 7 m, bị bớt đi một góc. Góc đó rộng $9 - 4 = 5$ m và cao $7 - 3 = 4$ m. Vậy diện tích hình chữ L là $9 \times 7 - 5 \times 4 = 63 - 20 = 43\ \text{m}^2$. Ta lại được 43.

::: proposition prop:arect-take-away (Bớt đi một phần)
Nếu một hình là một hình lớn hơn bị bớt đi một phần, thì diện tích của nó bằng diện tích hình lớn hơn trừ đi diện tích của phần đó.
:::

::: proof (Vì sao quy tắc đúng)
Hãy đặt phần đó trở lại. Hình và phần đó không chồng lên nhau, và cùng nhau chúng tạo thành hình lớn hơn. Vậy, theo quy tắc cộng các phần ở S3, diện tích của hình cộng diện tích của phần đó bằng diện tích hình lớn hơn. Hãy bớt diện tích của phần đó ở cả hai vế của tổng này, và bạn được quy tắc.
:::

Bớt đi thường nhanh hơn cộng vào. Đó là cách tốt nhất khi hình có một lỗ hổng bên trong, như ở ví dụ sau.

::: example ex:arect-path (Lối đi quanh bãi cỏ)
Một bãi cỏ dài 8 m và rộng 5 m. Một lối đi rộng 1 m chạy quanh nó, như ở @fig:arect-frame. Diện tích lối đi là bao nhiêu? Mép ngoài của lối đi dài $8 + 1 + 1 = 10$ m và rộng $5 + 1 + 1 = 7$ m. Hình chữ nhật lớn là $10 \times 7 = 70\ \text{m}^2$, và bãi cỏ là $8 \times 5 = 40\ \text{m}^2$. Lối đi là $70 - 40 = 30\ \text{m}^2$.
:::

::: figure fig:arect-frame {fig=s7-arect-frame width=0.5}
Một bãi cỏ 8 m nhân 5 m với một lối đi rộng 1 m chạy quanh nó.
:::

::: pitfall pit:arect-path-corners (Đừng quên các góc)
Ben tìm lối đi theo một cách khác: hai dải dài 8 m nhân 1 m và hai dải ngắn 5 m nhân 1 m, thành $8 + 8 + 5 + 5 = 26\ \text{m}^2$. Bạn ấy đã quên bốn góc của lối đi, mỗi góc 1 m nhân 1 m. Tính cả chúng, diện tích là $26 + 4 = 30\ \text{m}^2$. Hãy vẽ các phần lên hình để chắc chắn rằng chúng phủ kín cả lối đi, không có chỗ hở và không chồng lên nhau.
:::

## Các độ dài còn thiếu

Một sơ đồ thường chỉ cho một vài độ dài, và bạn tìm các độ dài khác từ chúng. Hãy nhìn @fig:arect-missing-lengths. Mọi góc của luống vườn đều là góc vuông.

::: figure fig:arect-missing-lengths {fig=s7-arect-missing-lengths width=0.5}
Một luống vườn hình chữ U. Hai độ dài của nó bị thiếu.
:::

Mép trên có ba đoạn: 3 m, chỗ khuyết, và 3 m. Cùng nhau chúng dài bằng mép dưới, 10 m. Vậy chỗ khuyết rộng $10 - 3 - 3 = 4$ m. Cạnh phải cao bằng cạnh trái, 6 m, vì các đoạn trên cùng ở cùng một độ cao. Bây giờ hãy bớt chỗ khuyết ra khỏi hình chữ nhật lớn: diện tích là $10 \times 6 - 4 \times 2 = 60 - 8 = 52\ \text{m}^2$.

::: example ex:arect-plan (Sơ đồ mặt sàn)
@fig:arect-plan là sơ đồ căn hộ của Ben. Căn hộ dài 10 m và rộng 7 m, nên sàn của nó là $70\ \text{m}^2$. Các phòng là phòng khách, $6 \times 4 = 24\ \text{m}^2$, nhà bếp, $4 \times 4 = 16\ \text{m}^2$, phòng ngủ, $5 \times 3 = 15\ \text{m}^2$, sảnh, $3 \times 3 = 9\ \text{m}^2$, và phòng tắm (WC), $2 \times 3 = 6\ \text{m}^2$. Hãy cộng chúng lại: $24 + 16 + 15 + 9 + 6 = 70\ \text{m}^2$. Tổng các phòng bằng cả mặt sàn, đó là một cách thử lại tốt.
:::

::: figure fig:arect-plan {fig=s7-arect-plan width=0.55}
Sơ đồ căn hộ của Ben, với năm phòng.
:::

::: check chk:arect-composite
1. Cắt hình chữ L ở @fig:arect-composite thành ba phần: một hình vuông 4 m nhân 4 m, một hình chữ nhật 4 m nhân 3 m và một hình chữ nhật 5 m nhân 3 m. Tìm lại diện tích của nó.
2. Một tấm ảnh 15 cm nhân 10 cm nằm trong một khung rộng 2 cm ở cả bốn phía. Tìm diện tích của khung.
3. Ở @fig:arect-plan, phòng ngủ được trải thảm mới giá 20 đồng mỗi mét vuông. Chi phí là bao nhiêu?
:::
