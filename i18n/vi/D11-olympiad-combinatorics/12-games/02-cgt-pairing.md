---
title: Đối xứng và ghép cặp
source: content/D11-olympiad-combinatorics/12-games/02-cgt-pairing.md
source_hash: "b71e3fca"
translator: agent
reviewed_by: ""
---

Việc gán nhãn của @thm:cgt-zermelo về nguyên tắc giải được mọi trò chơi hữu hạn, nhưng một trò chơi có nhiều thế không thể gán nhãn bằng tay. Một chiến lược mà ta mô tả được trong một dòng thường tốt hơn. Chiến lược lâu đời nhất loại này là bắt chước người chơi kia.

## Bắt chước người chơi kia

Hai đống, mỗi đống 5 viên sỏi, nằm trên bàn. Một nước đi lấy một số dương bất kỳ viên sỏi từ một đống, và người lấy viên sỏi cuối cùng thắng. Người đi sau thắng: mỗi khi người đi trước lấy một số viên sỏi từ một đống, người đi sau lấy bằng ấy viên từ đống kia. Sau mỗi lần đáp trả, hai đống lại bằng nhau. Vậy người đi trước luôn gặp hai đống bằng nhau, và người đi sau luôn có nước đi. Trò chơi hữu hạn, nên người đi trước là người bị kẹt ở cuối.

Lập luận này có ba phần, và mọi lập luận của mục này đều có cùng ba phần. Có một lớp các thế tốt, ở đây là các cặp đống bằng nhau. Từ một thế tốt, mọi nước đi đều dẫn tới một thế không tốt. Từ một thế như vậy, chiến lược có một nước đi trở lại một thế tốt, và ta phải kiểm tra rằng nước đi này hợp lệ. Người chơi luôn trở về một thế tốt không bao giờ hết nước đi, nên trong một trò chơi hữu hạn, người kia thua.

Một **chiến lược ghép cặp** là một chiến lược loại này trong đó nước đáp trả cho mỗi nước đi là nước đi cặp với nó trong một cách ghép cặp cố định. Nước đi cặp có thể là đống ở phía bên kia, ô đối diện trên bàn cờ, hoặc lỗ còn lại của một cặp. Một chiến lược gương ghép mỗi nước đi với ảnh của nó qua một phép đối xứng.

::: proposition prop:cgt-round-table (Đồng xu trên bàn tròn)
Hai người chơi lần lượt đặt các đồng xu giống nhau lên một chiếc bàn tròn. Một đồng xu phải nằm phẳng trên bàn, bên trong mép bàn, và không được chồng lên đồng xu nào đã có. Người chơi không thể đặt đồng xu là người thua. Khi đó người đi trước có một chiến lược thắng.
:::

::: proof
Cho mặt bàn là một hình tròn tâm $O$, và cho các đồng xu có bán kính $r$. Người đi trước đặt đồng xu đầu tiên với tâm tại $O$. Sau đó, mỗi khi người đi sau đặt một đồng xu có tâm $C$, người đi trước đặt một đồng xu có tâm $C'$, điểm đối xứng với $C$ qua $O$. @fig:cgt-mirror cho thấy điều này ở bên phải.

Ta chứng tỏ rằng sau mỗi nước đi của người đi trước, các đồng xu đối xứng qua phép quay nửa vòng quanh $O$. Điều này đúng sau đồng xu đầu tiên. Giả sử nó đúng, và người đi sau đặt một đồng xu tại $C$. Ta kiểm tra rằng nước đáp trả tại $C'$ hợp lệ.

- Đồng xu tại $C'$ nằm trên bàn, vì phép quay nửa vòng biến mặt bàn thành chính nó.
- Nó không chồng lên một đồng xu cũ. Nếu nó chồng lên một đồng xu cũ tại $D$, phép quay nửa vòng sẽ cho thấy đồng xu tại $C$ chồng lên đồng xu tại $D'$. Theo tính đối xứng, $D'$ cũng là tâm của một đồng xu cũ, và nước đi tại $C$ không hợp lệ.
- Nó không chồng lên đồng xu mới tại $C$. Hai đồng xu chồng lên nhau khi tâm của chúng cách nhau ít hơn $2r$. Khoảng cách từ $C$ đến $C'$ là $2\lvert OC \rvert$, nên chồng lên nhau nghĩa là $\lvert OC \rvert < r$. Khi đó đồng xu tại $C$ sẽ chồng lên đồng xu tại $O$.

Sau nước đáp trả, các đồng xu lại đối xứng. Vậy người đi trước luôn có nước đi. Các đồng xu không chồng lên nhau và nằm trong hình tròn, nên số đồng xu nhiều nhất bằng diện tích mặt bàn chia cho $\pi r^2$, và trò chơi kết thúc. Người đi sau là người không thể đi.
:::

Nước đi đầu tiên quan trọng. Một đồng xu ở tâm là ảnh của chính nó, và nó ngăn người đi sau dùng chỗ duy nhất mà nước đi gương thất bại. Cùng ý tưởng đó, một nước đi đầu tiên làm cho thế trở nên đối xứng, giúp thắng Kayles trong Mục 6 (@exr:cgt-kayles-first).

::: figure fig:cgt-mirror {fig=d11-cgt-mirror}
Trái: mười lỗ theo các cặp $(1, 2), (3, 4), \dots, (9, 10)$ và bốn cái chốt. Trong mỗi hàng, các đĩa tròn là các chốt. Trên: lúc bắt đầu, khi mọi cặp đều đầy hoặc trống. Giữa: người đi trước chuyển chốt của lỗ 2 sang lỗ 7. Dưới: người đi sau chuyển chốt của lỗ 1 sang lỗ 8, và mọi cặp lại đầy hoặc trống. Phải: các đồng xu trên bàn tròn. Đồng xu đầu tiên nằm ở tâm, và mỗi đồng xu sau đó của người đi sau, có đánh số, có nước đáp trả đối diện với nó qua tâm.
:::

## Các cặp lỗ

::: proposition prop:cgt-pegs (Putnam 2020, Bài B2)
Cho $k$ và $n$ là các số nguyên với $1 \le k < n$. Alice và Bob chơi một trò chơi với $k$ cái chốt trên một hàng $n$ lỗ. Lúc bắt đầu trò chơi, các chốt chiếm $k$ lỗ bên trái nhất. Một nước đi hợp lệ là chuyển một cái chốt sang một lỗ trống bất kỳ nằm xa hơn về bên phải. Hai người chơi đi luân phiên, Alice đi trước. Trò chơi kết thúc khi các chốt nằm ở $k$ lỗ bên phải nhất, nên người đến lượt đi không thể đi và do đó thua. Với những giá trị nào của $n$ và $k$ thì Alice có một chiến lược thắng?

Đây là Bài B2 của kỳ thi Putnam năm 2020 [@putnam2020]. Câu trả lời là: Alice thắng đúng khi $n$ hoặc $k$ lẻ.
:::

Trước hết xét các trường hợp nhỏ. Với $n = 4$ và $k = 2$, Alice có bốn nước đi từ các chốt ở lỗ 1 và 2, và một phép tìm kiếm ngắn cho thấy mỗi nước đi đó đều thua. Chương trình examples/D11/grundy chơi mọi ván với $n \le 12$ và xác nhận câu trả lời. Phép tìm kiếm gợi ý các cặp lỗ trong @fig:cgt-mirror.

::: proof
Đánh số các lỗ từ 1 đến $n$, từ trái sang phải. Một nước đi chuyển một chốt từ lỗ $p$ sang một lỗ trống $q > p$, và trò chơi hữu hạn, vì tổng các số của những lỗ có chốt tăng sau mỗi nước đi.

Chia các lỗ thành các khối. Mỗi khối là một cặp $\{h, h + 1\}$ gồm hai lỗ kề nhau hoặc một lỗ đơn, và các lỗ đơn duy nhất được phép là lỗ 1 và lỗ $n$. Gọi một thế là cân bằng nếu mỗi cặp đều đầy hoặc trống, lỗ 1 trống nếu nó là lỗ đơn, và lỗ $n$ có chốt nếu nó là lỗ đơn.

Ta khẳng định rằng người phải đi từ một thế cân bằng là người thua. Cho nước đi chuyển từ $p$ sang $q$. Một chốt ở lỗ $n$ không thể di chuyển, và không chốt nào có thể đến lỗ 1, nên $p$ và $q$ nằm trong các cặp, chẳng hạn $p$ trong cặp $A$ và $q$ trong cặp $B$. Cặp $A$ có một chốt, nên nó đầy, và $B$ có lỗ trống $q$, nên $B$ trống. Nói riêng $B \ne A$, và vì $q > p$ nên cặp $B$ nằm bên phải $A$. Nước đáp trả chuyển chốt còn lại của $A$ sang lỗ còn lại của $B$. Lỗ này trống và nằm bên phải mọi lỗ của $A$, nên nước đáp trả hợp lệ. Sau đó, $A$ trống, $B$ đầy, và thế lại cân bằng. Vậy người đáp trả luôn có nước đi, và người đi từ các thế cân bằng cuối cùng sẽ thua.

Còn lại việc chọn các khối. Các chốt bắt đầu ở các lỗ $1, \dots, k$.

- Nếu $n$ và $k$ đều chẵn, lấy các cặp $\{1, 2\}, \{3, 4\}, \dots, \{n - 1, n\}$. Lúc bắt đầu, $k/2$ cặp đầu tiên đầy, nên thế cân bằng, và Alice phải đi từ nó. Bob thắng.
- Nếu $n$ và $k$ đều lẻ, lấy các cặp $\{1, 2\}, \dots, \{n - 2, n - 1\}$ và lỗ đơn $n$. Alice chuyển chốt của lỗ $k$ sang lỗ $n$. Khi đó các chốt lấp đầy $(k - 1)/2$ cặp đầu tiên và lỗ $n$, một thế cân bằng.
- Nếu $n$ lẻ và $k$ chẵn, lấy lỗ đơn 1 và các cặp $\{2, 3\}, \dots, \{n - 1, n\}$. Alice chuyển chốt của lỗ 1 sang lỗ $k + 1 \le n$. Khi đó các chốt lấp đầy các lỗ từ 2 đến $k + 1$, tức là $k/2$ cặp đầu tiên.
- Nếu $n$ chẵn và $k$ lẻ, lấy các lỗ đơn 1 và $n$ và các cặp $\{2, 3\}, \dots, \{n - 2, n - 1\}$. Alice chuyển chốt của lỗ 1 sang lỗ $n$. Khi đó các chốt lấp đầy các lỗ từ 2 đến $k$, tức là $(k - 1)/2$ cặp đầu tiên, và lỗ $n$.

Trong ba trường hợp cuối, Bob phải đi từ một thế cân bằng, và Alice thắng.
:::

## Hai mối đe dọa cùng lúc

Một cách ghép cặp đáp trả một mối đe dọa bằng một nước đi. Một người chơi tạo ra hai mối đe dọa bằng một nước đi sẽ thắng, vì người kia chỉ đáp trả được một trong số đó. Bài toán tiếp theo dùng điều này.

::: proposition prop:cgt-polyhedron (Putnam 2002, Bài B2)
Xét một khối đa diện có ít nhất năm mặt sao cho từ mỗi đỉnh của nó có đúng ba cạnh xuất phát. Hai người chơi trò chơi sau: mỗi người chơi, đến lượt mình, ký tên lên một mặt chưa được ký. Người thắng là người đầu tiên ký được ba mặt có chung một đỉnh. Chứng tỏ rằng người ký trước sẽ luôn thắng nếu chơi tốt nhất có thể.

Đây là Bài B2 của kỳ thi Putnam năm 2002 [@putnam2002].
:::

Ta dùng hai sự kiện về một khối đa diện. Các đỉnh và các cạnh tạo thành một đồ thị phẳng liên thông, nên công thức Euler $v - e + f = 2$ của @thm:euler-formula đúng. Và hai mặt có chung nhiều nhất một cạnh, nên các mặt ở phía bên kia các cạnh của một mặt đều khác nhau.

::: proof
Trước tiên ta tìm một mặt có ít nhất bốn cạnh. Giả sử mỗi mặt là một tam giác. Mỗi cạnh nằm trên hai mặt, nên $3f = 2e$. Mỗi cạnh có hai đầu và mỗi đỉnh nằm trên ba cạnh, nên $3v = 2e$. Công thức Euler cho $\frac{2e}{3} - e + \frac{2e}{3} = 2$, nên $e = 6$ và $f = 4$. Điều này mâu thuẫn với $f \ge 5$.

Vậy có một mặt $A$ có $m \ge 4$ cạnh. Cho $B_1, \dots, B_m$ là các mặt ở phía bên kia các cạnh này, theo thứ tự quanh $A$, với các chỉ số lấy theo modulo $m$. Chúng là các mặt khác nhau. Các cạnh của $A$ kề với $B_i$ và $B_{i+1}$ gặp nhau tại một đỉnh của $A$, và ba mặt tại đỉnh này là $A$, $B_i$ và $B_{i+1}$.

Người đi trước ký $A$. Người đi sau ký một mặt. Chọn $i$ sao cho $B_{i-1}$, $B_i$ và $B_{i+1}$ đều chưa được ký. Điều này làm được: nếu người đi sau đã ký $B_j$, lấy $i = j + 2$, và khi đó $B_{i-1}$, $B_i$, $B_{i+1}$ là $B_{j+1}$, $B_{j+2}$, $B_{j+3}$, đều khác $B_j$ vì $m \ge 4$. Người đi trước ký $B_i$.

Bây giờ người đi trước đe dọa ký $B_{i-1}$, điều hoàn tất đỉnh của $A$, $B_{i-1}$ và $B_i$, và đe dọa ký $B_{i+1}$, điều hoàn tất đỉnh của $A$, $B_i$ và $B_{i+1}$. Người đi sau đã ký một mặt, nên nước đi tiếp theo chỉ cho người đi sau hai mặt và không có chiến thắng. Nước đi đó chặn được nhiều nhất một trong hai mối đe dọa. Khi đó người đi trước ký mặt còn lại và thắng.
:::

Điều kiện năm mặt là cần thiết. Trên một tứ diện, trò chơi kết thúc mà không có người thắng (@exr:cgt-tetrahedron).

::: check chk:cgt-pairing
1. Trong trò chơi hai đống, các đống có 5 và 8 viên sỏi. Ai thắng, và với nước đi đầu tiên nào?
2. Trong chứng minh của @prop:cgt-round-table, vì sao người đi trước đặt đồng xu đầu tiên ở tâm?
3. Với $n = 7$ và $k = 3$ trong @prop:cgt-pegs, nước đi đầu tiên của Alice là gì, và các khối là gì?
4. Trong chứng minh của @prop:cgt-polyhedron, vì sao mặt $A$ phải có ít nhất bốn cạnh chứ không phải ba?
:::
