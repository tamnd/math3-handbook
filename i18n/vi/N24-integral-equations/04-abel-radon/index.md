---
title: "Phương trình Abel và biến đổi Radon"
source: content/N24-integral-equations/04-abel-radon/index.md
source_hash: "55b5b45b"
translator: agent
reviewed_by: ""
---

Một hạt cườm trượt không ma sát dọc theo một sợi dây cong. Cho biết thời gian mà hạt cần để đi từ mỗi độ cao xuống mặt đất. Ta có tìm được hình dạng của sợi dây không? Niels Henrik Abel trả lời câu hỏi này trong những năm 1820. Lời đáp của ông giải một phương trình tích phân có nhân không bị chặn trên đường chéo.

::: figure fig:abeq-cycloid {fig=n24-abeq-cycloid width=0.95}
Ba hạt xuất phát từ trạng thái đứng yên ở các độ cao khác nhau trên một cung của đường cycloid. Bốn hình cho thấy chúng lúc xuất phát, rồi sau $\frac13$, sau $\frac23$ và sau toàn bộ thời gian trượt xuống. Chúng chạm mặt đất cùng một lúc.
:::

Cũng chính phương trình ấy đứng sau một câu hỏi khác. Một tia X đo tích phân của một mật độ trên một đường thẳng. Làm thế nào để tìm mật độ từ các tích phân này? Nếu mật độ chỉ phụ thuộc vào khoảng cách đến một điểm, thì ta lại gặp phương trình Abel. Johann Radon đưa trường hợp tổng quát về trường hợp này năm 1917, và ngày nay các máy quét trong bệnh viện tính các bức ảnh từ những dữ kiện như vậy.

Chương này theo phương trình ấy từ sợi dây đến máy quét. Trước hết ta giải phương trình bằng một công thức và xem nghiệm mất bao nhiêu độ trơn. Với một nhân tổng quát, ta không có công thức, nhưng vẫn có một định lý về sự tồn tại và tính duy nhất. Sau đó ta chuyển sang các hàm trên mặt phẳng. Ta chứng minh công thức của Radon, và ta chỉ ra rằng các đường thẳng không cắt một hình tròn xác định hàm ở bên ngoài hình tròn ấy. Mục cuối đo xem các sai số trong dữ kiện tăng lên thế nào.

## Mục tiêu

Sau chương này bạn có thể:

- giải phương trình Abel với dữ kiện cho trước, và quyết định phương trình có nghiệm hay không;
- nói được các giá trị kỳ dị của một tích phân cấp $\beta$ giảm nhanh đến mức nào, và điều đó có ý nghĩa gì đối với dữ kiện có sai số;
- xử lý một phương trình có nhân chỉ giống nhân của Abel ở gần đường chéo;
- tìm đường cong mà trên đó máng trượt có thời gian cho trước, và giải thích vì sao đường cycloid có cùng một thời gian từ mỗi độ cao;
- khôi phục một hàm xuyên tâm từ các tích phân của nó trên các đường thẳng, bằng một công thức và bằng một chương trình;
- tính giá trị của một hàm tại một điểm từ các trung bình của các tích phân của nó trên các đường thẳng;
- dùng chuỗi Fourier theo góc để biết các đường thẳng không cắt một hình tròn xác định được những gì;
- kiểm tra xem dữ kiện cho trước có thể là các tích phân trên các đường thẳng của một hàm hay không.

## Kiến thức cần có

Từ Chương 1 bạn cần các nhân kỳ dị yếu và các phương trình loại một (@def:volt-weak, @lem:volt-weak-composition, @thm:volt-first-kind). Từ Chương 3 bạn cần hai sự kiện về các giá trị kỳ dị (@lem:hske-approximation-numbers).

Từ N6 bạn cần định lý Fubini (@thm:fub-tonelli, @thm:fub-fubini), định lý hội tụ bị trội cùng các quy tắc cho tích phân phụ thuộc tham số (@thm:mct-dominated, @thm:mct-parameter-continuity, @thm:mct-parameter-derivative), các hàm liên tục tuyệt đối (@thm:ldiff-ftc) và tọa độ cực (@thm:cvar-polar). Một bài tập dùng các hàm làm trơn (@prop:lsp-mollify). Từ N3 bạn cần các đa thức Chebyshev (@def:sw-chebyshev-polynomial).

Từ N5 bạn cần các hàm $\Gamma$ và $B$ (@def:gz-beta, @prop:gz-beta-gamma, @thm:gz-reflection). Một số bài tập dùng thặng dư (@thm:res-residue-theorem). Từ N7 bạn cần các giá trị kỳ dị của một toán tử compact (@def:cst-singular-values). Từ N8 bạn cần định lý Fejér cho chuỗi Fourier (@thm:fejr-fejer), và biến đổi Fourier cùng với phép nghịch đảo của nó và định lý Plancherel (@thm:ftr-inversion, @thm:plch-plancherel).

Các hàm nhận giá trị phức. Hai hàm trong $L^1$ được xem là bằng nhau nếu chúng bằng nhau hầu khắp nơi. Các định lý của N6 cho hàm thực được dùng cho phần thực và cho phần ảo.
