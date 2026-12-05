# Robotik Öğrenme Notlarım

## 1. ROS 2 temelleri
- **Node:** Bir robot sistemindeki küçük programlardan biri. Her node tek bir işten sorumlu, örneğin biri motorları sürer, biri konumu hesaplar.
- **Topic (kanal):** Node'ların birbirine mesaj gönderdiği adres. Örnek: `/cmd_vel` hız komutları, `/odom` konum bilgisi. Kanal adı bir harf bile yanlış olursa mesaj ulaşmaz ve hata da çıkmaz.
- **Publisher ve subscriber:** Publisher bir kanala mesaj gönderir (mektup yazan), subscriber bir kanalı dinler ve mesaj gelince bir metot çalıştırır (posta kutusunu bekleyen).
- **Timer:** Bir metodu belirli aralıklarla otomatik çağırır. Metodu kendim çağırmam, ROS çağırır (callback).
- **Kontrol komutları:** `ros2 node list`, `ros2 topic list`, `ros2 topic echo /kanal` ile sistemin içini görebilirim.

## 2. Robotu kontrol etmek
- **Açık döngü:** "Şu kadar saniye git" der, sonucu kontrol etmez. Hatalar birikir. (Kare çizen kaplumbağa.)
- **Kapalı döngü:** Robot her an konumunu ölçer, hatasını hesaplar ve tepkisini ona göre ayarlar. (Hedefe giden kaplumbağa.)
- **P kontrol:** Hata ne kadar büyükse tepki o kadar büyük. `hız = K × mesafe`, `dönüş = K × açı farkı`. K katsayıları robotun ne kadar "hevesli" tepki vereceğini belirler.
- **Hız sınırı:** P kontrol uzaktayken çok yüksek hız ister. Sınır olmazsa robot hedefi aşar ve ilmek yapar. `min(K × mesafe, MAKS_HIZ)`.
- **Açı katlama:** Açı farkı −π ile +π arasına çekilmeli, yoksa robot kısa yol yerine neredeyse tam tur döner.
- **Durum makinesi:** Robotun "şu an ne yapıyorum" hafızası (`self.durum`, `self.hedef_no`). Hafıza `self` üzerinde tutulur ki metot çağrıları arasında kaybolmasın.

## 3. Robotu tarif etmek (URDF)
- **Link:** Robotun her katı parçası (gövde, tekerlek, sensör). Lego parçası gibi.
- **Joint:** İki link'i bağlayan eklem. Parçanın nereye takılı olduğunu (`origin`) ve nasıl hareket ettiğini (`continuous` döner, `fixed` sabit) söyler.
- **Visual, collision, inertial:** Görünüş, çarpışma şekli ve ağırlık. Collision ayrı tutulur çünkü fizik hesabı için basit şekiller çok daha hızlıdır.
- **Koordinatlar:** x ileri, y sol, z yukarı. Renkler RGB = XYZ. Birimler metre ve radyan.
- **`check_urdf`:** Dosyayı RViz'e vermeden önce hataları gösterir.

## 4. Simülasyon (Gazebo)
- **Köprü:** Gazebo ve ROS iki ayrı programdır, birbirinin dilini konuşmaz. Köprü aralarında tercümandır.
- **Köprü yönleri:** `]` ROS'tan Gazebo'ya (komutlar), `[` Gazebo'dan ROS'a (konum), `@` iki yönlü.
- **DiffDrive:** İki tekerleği farklı hızlarda döndürerek robotu yönlendiren eklenti. `Twist` mesajını tekerlek hızlarına çevirir.
- **Odometri:** Robotun tekerlek dönüşlerini sayarak "başladığım yerden ne kadar uzaklaştım" diye hesapladığı konum. Başlangıç noktası her zaman (0, 0).
- **Odometri kayması:** Tekerlekler zeminde kaydığı için küçük hatalar birikir. Robot kafasında doğru yerde olduğunu sanır ama gerçekte kayar. Çözüm: Lidar, kamera gibi dış sensörlerle konumu düzeltmek.

## 5. Araçlar
- **Launch dosyası:** Birden fazla programı tek komutla başlatır, tek Ctrl+C ile hepsini kapatır. ROS programları için `Node`, terminal komutları için `ExecuteProcess`.
- **İçerik ve yol farkı:** `robot_state_publisher` dosyanın içeriğini ister, `python3` dosyanın yolunu ister.
- **Git:** `commit` kayıt noktasını bilgisayarımda oluşturur, `push` GitHub'a gönderir. Akış: status → add → commit → push.

## Takıldığım ve çözdüğüm hatalar
- **Tab ve boşluk karışması:** Python girintide ikisini birlikte kabul etmez. Her zaman 4 boşluk.
- **`atan2` sırası:** `atan2(dy, dx)`, önce dy. Ters yazınca robot yanlış yöne gider.
- **Off-by-one:** Liste indeksleri 0'dan başlar, son eleman `len - 1`. Sınır değerlerde kodu kafamda çalıştırmalıyım.
- **Yanlış eksen:** `angular.y` değil `angular.z`. Python hata vermez, robot sadece dönmez.
- **XML iç içe yapısı:** `material`, `geometry`'nin içinde değil yanında. `/>` içi boş etiket demek.
- **Kanal adı:** `/ROS/odom` değil `/odom`. Emin değilsem `ros2 topic list` ile bakarım.
- **"Dün çalışıyordu":** Önce zincirdeki her program açık mı diye kontrol et.