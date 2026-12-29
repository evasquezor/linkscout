# LinkScout

## Synchrone Ausführung

Für den Test der synchronen Implementierung wurde folgende Website untersucht:

- **Testseite:** https://quotes.toscrape.com/
- **Anzahl der geprüften URLs:** 55
- **Benötigte Ausführungszeit:** 59,36 Sekunden

Die synchrone Implementierung überprüft die URLs nacheinander. Dadurch muss jede Anfrage abgeschlossen sein, bevor die nächste gestartet werden kann.

## Asynchrone Ausführung

Für den Test der asynchronen Implementierung wurde dieselbe Website wie bei der synchronen Ausführung untersucht.

Die Anzahl der geprüften URLs blieb ebenfalls unverändert.

- **Testseite:** https://quotes.toscrape.com/
- **Anzahl der geprüften URLs:** 55
- **Benötigte Ausführungszeit:** 2,47 Sekunden

Durch die Verwendung von `asyncio` und `httpx.AsyncClient` können mehrere HTTP-Requests gleichzeitig ausgeführt werden. Dadurch müssen die Anfragen nicht mehr nacheinander auf ihre jeweiligen Antworten warten.

Im Vergleich zur synchronen Implementierung konnte die Ausführungszeit erheblich reduziert werden.