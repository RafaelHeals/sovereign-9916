import AurixExtension from './Aurix_Out_Extension';

// Logic for EtherealVRControl component
const [coreIntegrity, setCoreIntegrity] = useState(27.07);
const [restorationStatus, setRestorationStatus] = useState('$0.00');

useEffect(() => {
  const syncAurix = async () => {
    try {
      const data = await AurixExtension.getCoreIntegrity();
      setEquity(data.balance);
      const fund = AurixExtension.syncRestorationProtocol(data.balance);
      setRestorationStatus(fund);
    } catch (error) {
      console.log("AURIX_SYNC_DELAY: Retrying handshake...");
    }
  };
  const interval = setInterval(syncAurix, 2000);
  return () => clearInterval(interval);
}, []);
