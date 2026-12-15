---
title: Vẽ tiếp hình
source: content/S7-shapes-area-and-volume/04-folding-and-turning/03-symm-complete.md
source_hash: "86d4cee3"
translator: agent
reviewed_by: ""
---

Trên giấy kẻ ô vuông, ta có thể vẽ tiếp một hình mà không cần gấp và không cần gương. Ta đếm ô. @prop:symm-point-image cho ta biết cách làm: mỗi điểm đi tới một điểm ở phía bên kia, cách đường thẳng một khoảng như cũ, đi thẳng sang.

## Trục chạy theo đường kẻ ô

Hãy nhìn @fig:symm-complete. Một nửa chiếc tên lửa được tô màu ở bên trái một đường thẳng đứng. Để vẽ tiếp, hãy lấy từng ô đã tô một.

1. Đếm xem ô đó cách đường thẳng bao nhiêu ô. Ô ở trên cùng cách đường thẳng 0 ô: nó chạm vào đường thẳng.
2. Đếm cùng số ô đó tính từ đường thẳng ở phía bên kia, trên cùng hàng. Tô ô ấy.
3. Làm như vậy với mọi ô đã tô. Rồi kiểm tra bằng một cái gương đặt trên đường thẳng.

::: figure fig:symm-complete {fig=s7-symm-complete width=0.95}
(a) Một nửa chiếc tên lửa ở bên trái đường thẳng. (b) Mỗi ô được chép sang ô ở phía bên kia, cách đường thẳng một khoảng như cũ, trên cùng hàng.
:::

Bản chép không giống với việc trượt nửa hình sang bên phải. Một ô gần đường thẳng vẫn ở gần đường thẳng, và một ô xa đường thẳng vẫn ở xa nó. Cánh trái của tên lửa trở thành cánh phải. Nếu bạn trượt nửa hình thay vì lật nó, cả hai cánh sẽ chĩa về cùng một hướng, và tên lửa không đối xứng.

::: example ex:symm-count-squares (Đếm từ đường thẳng)
Một trục đối xứng chạy dọc từ trên xuống dưới một lưới ô vuông. Một ô được tô nằm ở hàng 3, và giữa nó với đường thẳng có 4 ô. Ảnh của nó ở đâu? Ảnh cũng nằm ở hàng 3, ở phía bên kia đường thẳng, và giữa nó với đường thẳng có 4 ô. Các hàng không đổi khi trục là đường thẳng đứng. Các cột không đổi khi trục là đường nằm ngang.
:::

## Trục đi chéo qua các ô

Một trục đối xứng cũng có thể đi chéo qua các ô từ góc này sang góc kia, như trong @fig:symm-diagonal-mirror. Khi đó cách đếm khác đi. Đánh số các cột từ trái sang và các hàng từ dưới lên, bắt đầu từ 0. Điểm P ở góc ô cách 5 sang ngang và 2 lên trên. Ảnh $P'$ của nó ở 2 sang ngang và 5 lên trên. Nếp gấp đổi chỗ hai số cho nhau.

::: figure fig:symm-diagonal-mirror {fig=s7-symm-diagonal-mirror width=0.5}
Một trục đối xứng đi chéo qua lưới ô vuông từ góc này sang góc kia. Mỗi ô được tô có ảnh của nó ở phía bên kia. Đoạn thẳng $PP'$ gặp đường thẳng theo một góc vuông.
:::

Vì sao cách này đúng? Đoạn thẳng từ P tới $P'$ đi chéo qua các ô, lên trên và sang trái. Đường thẳng đi chéo qua các ô, lên trên và sang phải. Hai đường chéo của một hình vuông cắt nhau theo một góc vuông, nên đoạn thẳng cắt đường thẳng theo một góc vuông. Nó gặp đường thẳng tại góc ô 3.5 sang ngang và 3.5 lên trên, ở giữa đường đi. Đây chính là điều @prop:symm-point-image nói về một điểm và ảnh của nó.

::: check chk:symm-grid
1. Trên một lưới có trục thẳng đứng, một ô được tô chạm vào trục ở bên trái. Ảnh của nó ở đâu?
2. Trên một lưới có trục đi chéo từ góc này sang góc kia, như trong @fig:symm-diagonal-mirror, một điểm ở 4 sang ngang và 1 lên trên. Ảnh của nó ở đâu?
3. Vẽ một chữ L in hoa trên giấy kẻ ô vuông, cách một trục thẳng đứng hai ô về bên trái. Vẽ ảnh của nó. Chân của ảnh chĩa về hướng nào?
:::

## Trò chơi: Tranh soi gương

Một trò chơi cho hai người. Vẽ một lưới 8 nhân 6 ô và một trục đối xứng dọc chính giữa, như trong @fig:symm-game.

::: figure fig:symm-game {fig=s7-symm-game width=0.5}
Một ván chơi đang diễn ra. Người chơi 2 đặt ô 4 gần đường thẳng hơn một ô so với chỗ đúng. Ô nét đứt là chỗ đúng.
:::

1. Người chơi 1 tô một ô ở bên trái đường thẳng và viết số 1 vào đó.
2. Người chơi 2 tô ô ảnh ở bên phải và cũng viết số 1 vào đó.
3. Hai người chơi tiếp với 2, 3, 4 và cứ thế, tới 10.
4. Cuối ván, người chơi 1 kiểm tra từng ô của người chơi 2 bằng một cái gương đặt trên đường thẳng. Người chơi 2 được một điểm cho mỗi ô ở đúng chỗ.
5. Rồi hai người đổi vai và chơi trên một lưới mới. Ai nhiều điểm hơn thì thắng.

Muốn trò chơi khó hơn, hãy vẽ trục đi chéo qua lưới từ góc này sang góc kia.
